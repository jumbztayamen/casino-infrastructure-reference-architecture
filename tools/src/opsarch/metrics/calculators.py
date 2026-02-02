from __future__ import annotations

from typing import Iterable


def mean(values: Iterable[float]) -> float:
    vals = list(values)
    return sum(vals) / len(vals) if vals else 0.0


def calculate_mttr(durations_minutes: Iterable[float]) -> float:
    return mean(durations_minutes)
