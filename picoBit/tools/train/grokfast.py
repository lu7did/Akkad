"""Grokfast-EMA for picoBit; gradients only, no change to model/export format."""
from __future__ import annotations
import math
import torch

DEFAULT_ALPHA = 0.98
DEFAULT_BETA = 2.0


def configuration(saved, enable=None, alpha=None, beta=None):
    """Resolve extension overrides, inheriting the checkpoint's settings."""
    prior = saved or dict(enabled=False, alpha=DEFAULT_ALPHA, beta=DEFAULT_BETA)
    result = dict(enabled=prior['enabled'] if enable is None else enable,
                  alpha=prior['alpha'] if alpha is None else alpha,
                  beta=prior['beta'] if beta is None else beta)
    if (type(result['enabled']) is not bool or not math.isfinite(result['alpha'])
            or not 0 <= result['alpha'] < 1 or not math.isfinite(result['beta'])
            or result['beta'] < 0):
        raise ValueError('Grokfast: alpha debe estar en [0,1) y beta >= 0, ambos finitos')
    if not result['enabled'] and (alpha is not None or beta is not None):
        raise ValueError('Grokfast: alpha/beta requieren Grokfast habilitado')
    return result


class GrokfastEMA:
    def __init__(self, model, config, saved=None):
        self.config = config.copy()
        self.params = {name: p for name, p in model.named_parameters() if p.requires_grad}
        self.ema = {}
        self.updates = 0
        if saved is not None:
            if set(saved) != {'updates', 'ema'} or type(saved['updates']) is not int or saved['updates'] < 1:
                raise ValueError('Estado EMA inválido')
            if set(saved['ema']) != set(self.params):
                raise ValueError('Parámetros EMA incompatibles')
            self.updates = saved['updates']
            for name, p in self.params.items():
                v = saved['ema'][name]
                if not isinstance(v, torch.Tensor) or v.shape != p.shape or v.dtype != p.dtype or not torch.isfinite(v).all():
                    raise ValueError(f'EMA inválida: {name}')
                self.ema[name] = v.detach().to(device=p.device, dtype=p.dtype).clone()

    @torch.no_grad()
    def apply(self, measure=False):
        """Call once per optimizer step, after backward. Measure last batch only."""
        alpha, beta = self.config['alpha'], self.config['beta']
        raw, slow, applied = [], [], []
        for name, p in self.params.items():
            g = p.grad
            if g is None:
                raise RuntimeError(f'Grokfast: gradiente ausente para {name}')
            if measure:
                raw.append(g.detach().square().sum())
            h = self.ema.get(name)
            if h is None:
                h = self.ema[name] = g.detach().clone()
            else:
                h.mul_(alpha).add_(g, alpha=1-alpha)
            if measure:
                slow.append(h.square().sum())
            g.add_(h, alpha=beta)
            if measure:
                applied.append(g.square().sum())
        self.updates += 1
        if measure:
            norms = torch.stack([torch.stack(v).sum().sqrt() for v in (raw, slow, applied)]).cpu().tolist()
            if not all(math.isfinite(v) for v in norms):
                raise FloatingPointError('Grokfast: norma de gradiente no finita')
            return dict(gradient_l2=norms[0], grokfast_ema_l2=norms[1],
                        grokfast_applied_gradient_l2=norms[2])
        return {}

    def state_dict(self):
        return dict(updates=self.updates, ema={k: v.detach().cpu().clone() for k, v in self.ema.items()})
