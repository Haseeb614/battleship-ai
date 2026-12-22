"""Statistical checks for the experiment reports."""

import math

import pytest

from battleship.metrics import mean_ci95, wilson_interval


def test_sparse_mean_intervals() -> None:
    assert all(math.isnan(x) for x in mean_ci95([]))
    assert mean_ci95([7]) == (7, 7, 7)
    mean, low, high = mean_ci95([2, 4, 6])
    assert low < mean < high
    assert mean - low == pytest.approx(high - mean)


def test_wilson_complements_and_empty_sample() -> None:
    assert wilson_interval(0, 0) == (0, 1)
    for wins in range(11):
        low, high = wilson_interval(wins, 10)
        assert wilson_interval(10 - wins, 10) == pytest.approx((1 - high, 1 - low))
