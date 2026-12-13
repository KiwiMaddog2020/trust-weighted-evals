"""Model-id refresh (December 2026) for adjudicator/trio_adjudicate.py.

Before this refresh every current Claude id ("claude-opus-5-5", "Opus 5.5",
"claude-haiku-5-5", ...) resolved to no family, so its findings carried
weight 0 and were dropped from adjudication without a warning. These tests pin
the version-tolerant resolution and, above all, that the fix grants no new
authority: only the declared adjudicator's top model holds the seat.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
MOD = REPO / "adjudicator" / "trio_adjudicate.py"

_spec = importlib.util.spec_from_file_location("trio_adjudicate_refresh", MOD)
adj = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(adj)

W = adj.load_policy()["weights"]

CURRENT_CLAUDE_IDS = (
    "claude-haiku-5-5",
    "claude-sonnet-5-5",
    "claude-opus-5-5",
    "claude-fable-5-2",
)


def test_current_claude_ids_resolve_to_claude_family() -> None:
    for model_id in CURRENT_CLAUDE_IDS:
        assert adj._canonical_family(model_id) == "claude", model_id
        assert adj.engine_weight(model_id, W) == 9, model_id


def test_versioned_short_labels_resolve() -> None:
    assert adj.engine_weight("Opus 5.5", W) == 9
    assert adj.engine_weight("Haiku 4.5", W) == 9
    assert adj.engine_weight("Fable 5.2", W) == 9
    assert adj.engine_weight("gpt-6", W) == 8.5
    assert adj.engine_weight("Gemini 3", W) == 8


def test_existing_labels_unchanged() -> None:
    assert adj.engine_weight("Opus 4.8", W) == 9
    assert adj.engine_weight("GPT-5.5", W) == 8.5
    assert adj.engine_weight("claude", W) == 9
    assert adj.engine_weight("Claude Code", W) == 9
    assert adj.engine_weight("anthropic", W) == 9
    assert adj.engine_weight("mystery-model", W) == 0
    assert adj.engine_weight("mystery-model-7", W) == 0
    assert adj.engine_weight("", W) == 0


def test_only_top_model_holds_the_seat_under_full_ids() -> None:
    assert adj.is_adjudicator("claude-opus-5-5", W) is True
    assert adj.is_adjudicator("Opus 5.5", W) is True
    for model_id in ("claude-haiku-5-5", "claude-sonnet-5-5", "Haiku 4.5",
                     "Sonnet 5.5", "anthropic-haiku-5-5"):
        assert adj.is_adjudicator(model_id, W) is False, model_id


def test_fable_holds_the_seat_by_owner_decision() -> None:
    # Owner decision 2026-12-13: Fable is a top Claude model and holds the seat.
    for model_id in ("fable", "Fable 5.2", "claude-fable-5-2"):
        assert adj.is_adjudicator(model_id, W) is True, model_id


def test_sensitive_finding_from_fable_acts() -> None:
    out = adj.adjudicate(
        [{"engine": "claude-fable-5-2", "confidence": 0.99, "claim": "auth bypass"}],
        weights=W,
        sensitive=True,
    )
    assert out[0]["verdict"] == adj.ACT


def test_sensitive_finding_from_subtop_full_id_escalates() -> None:
    for model_id in ("claude-haiku-5-5", "claude-sonnet-5-5"):
        out = adj.adjudicate(
            [{"engine": model_id, "confidence": 0.99, "claim": "auth bypass"}],
            weights=W,
            sensitive=True,
        )
        assert out[0]["verdict"] == adj.ESCALATE, model_id


def test_sensitive_finding_from_current_opus_acts() -> None:
    out = adj.adjudicate(
        [{"engine": "claude-opus-5-5", "confidence": 0.9, "claim": "auth bypass"}],
        weights=W,
        sensitive=True,
    )
    assert out[0]["verdict"] == adj.ACT


def test_same_family_tiers_are_not_cross_engine_agreement() -> None:
    # Two Claude tiers concurring is one lineage, never cross-engine agreement.
    out = adj.adjudicate(
        [
            {"engine": "claude-haiku-5-5", "confidence": 0.6, "claim": "x"},
            {"engine": "claude-sonnet-5-5", "confidence": 0.6, "claim": "x"},
        ],
        weights=W,
        sensitive=False,
    )
    assert out[0]["families"] == ["claude"]
    assert out[0]["agreement"] is False
