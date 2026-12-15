# SPDX-License-Identifier: LicenseRef-JEPA-NC-1.0
"""Research-only tests, separate from claim-grade federation results."""
import dataclasses
import importlib.util
import sys
from pathlib import Path

import torch

from research_nc.federated_qat import linear_qat


def test_linear_ste_preserves_contract():
    layer = torch.nn.Linear(8, 4)
    x = torch.linspace(-1, 1, 8).reshape(1, 8).requires_grad_()
    keys = tuple(layer.state_dict())
    params = tuple(id(p) for p in layer.parameters())
    with linear_qat(layer) as calls:
        layer(x).square().sum().backward()
        assert calls[0] == 1
        assert torch.isfinite(layer.weight.grad).all()
        assert torch.isfinite(x.grad).all()
    assert tuple(layer.state_dict()) == keys
    assert tuple(id(p) for p in layer.parameters()) == params
    assert "forward" not in layer.__dict__


def test_real_coordinator_round_with_qat(tmp_path):
    path = Path(__file__).resolve().parents[1] / "tests/e2e/test_toy_pipeline.py"
    spec = importlib.util.spec_from_file_location("_qat_toy_fixture", path)
    fixture = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = fixture
    spec.loader.exec_module(fixture)
    cfg = fixture._toy_cfg(tmp_path / "unused")
    cfg = dataclasses.replace(
        cfg, run_mode="coordinator",
        determinism=dataclasses.replace(cfg.determinism, deterministic_aggregation=True),
    )
    transport = fixture.InProcessTransport()
    coordinator = fixture.Coordinator(cfg, transport=transport)
    initial = coordinator.global_state_hash()
    state = coordinator.global_state()

    class QATParticipant(fixture._TestParticipant):
        def _run_inner_loop(self, cfg, encoder, predictor, action_head, objective):
            keys = (tuple(encoder.state_dict()), tuple(predictor.state_dict()))
            with linear_qat(encoder, predictor, action_head) as calls:
                loss = super()._run_inner_loop(cfg, encoder, predictor, action_head, objective)
                assert calls[0] > 0
            assert keys == (tuple(encoder.state_dict()), tuple(predictor.state_dict()))
            assert torch.isfinite(torch.tensor(loss))
            return loss

    for index in range(2):
        windows = fixture._toy_windows()
        if index:
            windows = [dataclasses.replace(w, obs=w.obs + 0.05) for w in windows]
        pid = f"participant-{index}"
        p = QATParticipant(cfg, participant_id=pid, transport=transport, windows=windows)
        update = p.local_round(state, state.sketch_seed)
        transport.submit_update(participant_id=pid, round_index=state.round_index, update=update)
    assert coordinator.try_round() is fixture.RoundState.CLOSED
    assert coordinator.global_state_hash() != initial
    assert coordinator.ledger_records()
