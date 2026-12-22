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
