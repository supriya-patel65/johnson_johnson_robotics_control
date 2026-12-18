"""Simple design-factor model used in Task 2 of the Forage simulation."""
from __future__ import annotations

import math


def _validate_finite_number(name: str, value: float) -> None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a number")
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite")


def simulate_design(
    *,
    base_response_time_s: float = 0.20,
    base_durability_score: float = 75.0,
    efficiency_factor: float,
    reinforcement_factor: float,
) -> dict[str, float]:
    """Apply the task's proportional response-time and durability formulas.

    response_after = base_response_time * (1 - efficiency_factor)
    durability_after = base_durability * (1 + reinforcement_factor)

    These are simplified scenario calculations, not physical validation.
    """
    _validate_finite_number("base_response_time_s", base_response_time_s)
    _validate_finite_number("base_durability_score", base_durability_score)
    _validate_finite_number("efficiency_factor", efficiency_factor)
    _validate_finite_number("reinforcement_factor", reinforcement_factor)

    if base_response_time_s < 0:
        raise ValueError("base_response_time_s cannot be negative")
    if base_durability_score < 0:
        raise ValueError("base_durability_score cannot be negative")
    if not 0 <= efficiency_factor <= 1:
        raise ValueError("efficiency_factor must be between 0 and 1")
    if not 0 <= reinforcement_factor <= 1:
        raise ValueError("reinforcement_factor must be between 0 and 1")

    improved_response = base_response_time_s * (1 - efficiency_factor)
    improved_durability = base_durability_score * (1 + reinforcement_factor)

    return {
        "base_response_time_s": float(base_response_time_s),
        "improved_response_time_s": float(improved_response),
        "response_time_reduction_percent": float(efficiency_factor * 100),
        "base_durability_score": float(base_durability_score),
        "improved_durability_score": float(improved_durability),
        "durability_increase_percent": float(reinforcement_factor * 100),
    }
