"""Kraken v0.1.37: compatible, persistent extension plans and LR scheduling."""
import math


def extension_for_epoch(extensions, epoch):
    """Return the immutable segment which produced a committed epoch."""
    return next((p for p in extensions if p['start_epoch'] < epoch <= p['target_epoch']), None)


def resolve_extensions(state, original_epochs, requested=None, requested_min_lr=None):
    """Return (segments, target, new_segment). Never mutate the supplied state."""
    if requested_min_lr is not None and requested is None:
        raise ValueError('--extend-min-lr requires --extend')
    if requested is not None and requested < 1:
        raise ValueError('--extend must be a positive absolute epoch target')
    if state is None:
        if requested is not None:
            raise RuntimeError('--extend requires a completed original training plan')
        return [], original_epochs, False

    history = state['history']
    if not history or any(r['epoch'] != i for i, r in enumerate(history, 1)):
        raise RuntimeError('Invalid Kraken history; preserve checkpoints')
    completed = history[-1]['epoch']
    segments = list(state.get('extensions', []))
    target = original_epochs
    for segment in segments:
        start, end = segment['start_epoch'], segment['target_epoch']
        hi, lo = segment['start_lr'], segment['min_lr']
        if (segment.get('version') != 1 or start != target or
                not isinstance(end, int) or end <= start or completed < start or
                not math.isfinite(hi) or not math.isfinite(lo) or not 0 < lo <= hi or
                hi != history[start-1]['lr']):
            raise RuntimeError('Invalid stored extension plan; preserve checkpoints')
        target = end
    if completed > target:
        raise RuntimeError('History exceeds the stored training target')
    if state['complete'] and state.get('stop_reason') == 'max_epochs' and completed != target:
        raise RuntimeError('Completed plan does not match its target')

    if requested is None:
        return segments, target, False
    if segments and requested == target:
        # Explicit repetition is idempotent, including after a reboot.
        if requested_min_lr is not None and requested_min_lr != segments[-1]['min_lr']:
            raise ValueError('Extension learning rate differs from stored plan')
        return segments, target, False
    if requested <= target:
        raise ValueError(f'--extend must exceed the existing target ({target})')
    if not state['complete'] or state.get('stop_reason') != 'max_epochs' or completed != target:
        raise RuntimeError('--extend requires a fully completed max_epochs plan; resume it first')
    hi = float(history[-1]['lr'])
    lo = hi / 3 if requested_min_lr is None else requested_min_lr
    if not math.isfinite(hi) or not math.isfinite(lo) or not 0 < lo <= hi:
        raise ValueError('Extension LR must satisfy 0 < min_lr <= last committed LR')
    segment = dict(version=1, start_epoch=completed, target_epoch=requested,
                   start_lr=hi, min_lr=lo)
    return segments + [segment], requested, True


def scheduled_lr(epoch, step, steps, original_epochs, original_lr, original_min_lr, extension=None):
    """Original cosine unchanged; extensions begin exactly at their parent's final LR."""
    if extension is None:
        origin, target, hi, lo = 0, original_epochs, original_lr, original_min_lr
    else:
        origin, target = extension['start_epoch'], extension['target_epoch']
        hi, lo = extension['start_lr'], extension['min_lr']
    if not 0 <= step < steps or not origin < epoch <= target:
        raise ValueError('Learning rate cursor outside schedule')
    if extension is not None:
        if epoch == origin + 1 and step == 0: return hi
        if epoch == target and step == steps - 1: return lo
    frac = ((epoch - origin - 1)*steps + step) / max(1, (target-origin)*steps - 1)
    return lo + (hi-lo)*.5*(1+math.cos(math.pi*frac))
