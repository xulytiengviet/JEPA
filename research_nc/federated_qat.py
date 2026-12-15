# SPDX-License-Identifier: LicenseRef-JEPA-NC-1.0
"""Opt-in QAT of called nn.Linear modules in real Lensemble local training.

Only float master state_dict is aggregated. No quantized wire protocol, no
INTACT actor federation, no fused-attention projection substitution.
"""
from contextlib import contextmanager

import torch
from torch import nn
from torch.nn import functional as F


def fake_weight(w):
    scale = w.detach().abs().mean(dim=-1, keepdim=True)
    scale = torch.where(scale > 0, scale, torch.ones_like(scale))
    q = torch.where(w > scale * 0.5, 1, torch.where(w < -scale * 0.5, -1, 0))
    value = q.to(w.dtype) * scale
    return w + (value - w).detach()


def fake_activation(x):
    scale = x.detach().abs().amax(dim=-1, keepdim=True) / 127
    scale = torch.where(scale > 0, scale, torch.ones_like(scale))
    value = torch.floor(x / scale + 0.5).clamp(-127, 127) * scale
    return x + (value - x).detach()


@contextmanager
def linear_qat(*models):
    """Scoped forward replacement; preserve keys, parameters and optimizer identity."""
    saved = []
    calls = [0]
    try:
        for root in models:
            for layer in root.modules():
                if not isinstance(layer, nn.Linear) or any(layer is item[0] for item in saved):
                    continue
                had_override = "forward" in layer.__dict__
                previous = layer.forward
                saved.append((layer, previous, had_override))

                def forward(x, layer=layer):
                    calls[0] += 1
                    return F.linear(fake_activation(x), fake_weight(layer.weight), layer.bias)

                layer.forward = forward
        if not saved:
            raise ValueError("no supported linear projections")
        yield calls
    finally:
        for layer, previous, had_override in reversed(saved):
            if had_override:
                layer.forward = previous
            else:
                del layer.forward
