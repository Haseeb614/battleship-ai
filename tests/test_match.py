"""Match coordination and replay invariants."""

import pytest

from battleship import Config
from battleship.match import Match


def test_invalid_salvo_does_not_advance_rng_or_history() -> None:
    cfg = Config(seed=13, mode="B")
    match = Match(cfg, human=True)
    control = Match(cfg, human=True)
    with pytest.raises(ValueError):
        match.step([0, 0, 1])
    assert not match.history and not match.decision_times
    assert match.step([0, 1, 2]) == control.step([0, 1, 2])


@pytest.mark.parametrize("agent", ["SEARCH", "GAME", "LP", "BAYES", "HMM", "QL", "CSP", "LOGIC", "GA"])
def test_human_replay_matches_agent_environment(agent: str) -> None:
    cfg = Config(n=6, agent=agent, mode="B", enemy="E2", max_turns=6, seed=42)
    auto = Match(cfg, game_index=2)
    replay = Match(cfg, game_index=2, human=True)
    while not auto.done:
        outcome = auto.step()
        assert replay.step(list(outcome.salvo)) == outcome
    assert replay.done and replay.history == auto.history
