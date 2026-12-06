"""One persistent accelerator thread; one active ticket, no backlog.

Cancellation is cooperative between batches; it cannot preempt a running kernel.
A timed-out ticket is never reused and its output cannot reach another search.
"""
import queue
import threading
import time


class Cancellation:
    def __init__(self, external):
        self.local=threading.Event(); self.external=external
    def is_set(self):
        return self.local.is_set() or (self.external is not None and self.external.is_set())
    def set(self): self.local.set()


class Ticket:
    def __init__(self, fn, deadline, stop):
        self.fn=fn; self.deadline=deadline; self.stop=Cancellation(stop)
        self.done=threading.Event(); self.value=None; self.error=None
        self.submitted=time.monotonic(); self.started=None; self.ended=None
    def cancel(self): self.stop.set()
    def wait(self, deadline=None):
        limit=self.deadline if deadline is None else deadline if self.deadline is None else min(deadline,self.deadline)
        # Poll external stop independently of any ongoing XPU kernel.
        while not self.done.is_set():
            if self.stop.is_set(): self.cancel(); raise TimeoutError('LLM cancelled')
            remaining=.005 if limit is None else min(.005,limit-time.monotonic())
            if remaining<=0: self.cancel(); raise TimeoutError('LLM proposal timeout')
            self.done.wait(remaining)
        if self.stop.is_set() or (limit is not None and self.ended>limit):
            self.cancel(); raise TimeoutError('LLM late/cancelled result')
        if self.error is not None: raise self.error
        return self.value
    def metrics(self):
        return dict(worker_queue_ms=(self.started-self.submitted)*1000 if self.started else None,
                    worker_compute_ms=(self.ended-self.started)*1000 if self.ended and self.started else None,
                    worker_pending=not self.done.is_set())


class ProposalWorker:
    def __init__(self):
        self.lock=threading.Lock(); self.q=queue.Queue(maxsize=1)
        self.active=None; self.closed=False
        self.thread=threading.Thread(target=self._loop,name='NanoGPT-persistent',daemon=True)
        self.thread.start()
    def submit(self,fn,deadline=None,stop=None):
        with self.lock:
            if self.closed: raise RuntimeError('LLM worker closed')
            if self.active is not None: raise TimeoutError('LLM busy (previous ticket draining)')
            if deadline is not None and time.monotonic()>=deadline: raise TimeoutError('LLM deadline')
            ticket=Ticket(fn,deadline,stop); self.active=ticket; self.q.put_nowait(ticket)
            return ticket
    def _loop(self):
        while True:
            ticket=self.q.get()
            if ticket is None: return
            ticket.started=time.monotonic()
            try:
                if ticket.stop.is_set(): raise TimeoutError('LLM cancelled before execution')
                ticket.value=ticket.fn(ticket.stop)
            except Exception as exc: ticket.error=exc
            finally:
                ticket.ended=time.monotonic()
                with self.lock:
                    self.active=None
                    ticket.done.set()
                    should_exit = self.closed
            if should_exit:
                return
    def close(self, timeout=2.):
        with self.lock:
            if not self.closed:
                self.closed=True
                if self.active is not None: self.active.cancel()
                else: self.q.put_nowait(None)
        self.thread.join(timeout)
        return not self.thread.is_alive()
