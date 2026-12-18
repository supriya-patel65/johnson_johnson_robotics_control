import csv

import pytest

from src.control_diagnostics import (
    benchmark_callable,
    benchmark_actions,
    summarize_timings,
    write_results_csv,
)
from src.robotic_arm_simulation import simulate_design


def test_benchmark_callable_returns_requested_sample_count():
    values = benchmark_callable(lambda: sum(range(10)), iterations=5, warmup=2)
    assert len(values) == 5
    assert all(value >= 0 for value in values)


def test_benchmark_callable_rejects_invalid_counts():
    with pytest.raises(ValueError):
        benchmark_callable(lambda: None, iterations=0)
    with pytest.raises(ValueError):
        benchmark_callable(lambda: None, warmup=-1)


def test_summarize_timings_known_values():
    result = summarize_timings([1.0, 2.0, 3.0, 4.0, 5.0])
    assert result["samples"] == 5
    assert result["mean_ms"] == 3.0
    assert result["median_ms"] == 3.0
    assert result["min_ms"] == 1.0
    assert result["max_ms"] == 5.0
    assert result["p95_ms"] == 5.0


def test_summarize_timings_rejects_empty_or_invalid_values():
    with pytest.raises(ValueError):
        summarize_timings([])
    with pytest.raises(ValueError):
        summarize_timings([1.0, -0.1])


def test_benchmark_actions_and_write_csv(tmp_path):
    rows = benchmark_actions(
        {"example_action": lambda: sum(range(5))},
        iterations=3,
        warmup=1,
    )
    assert rows[0]["action"] == "example_action"
    assert rows[0]["samples"] == 3
    output = write_results_csv(rows, tmp_path / "results" / "benchmark.csv")
    assert output.exists()
    with output.open(newline="", encoding="utf-8") as handle:
        saved = list(csv.DictReader(handle))
    assert saved[0]["action"] == "example_action"


def test_task_two_design_model():
    result = simulate_design(
        base_response_time_s=0.20,
        base_durability_score=75,
        efficiency_factor=0.20,
        reinforcement_factor=0.10,
    )
    assert result["improved_response_time_s"] == pytest.approx(0.16)
    assert result["improved_durability_score"] == pytest.approx(82.5)


@pytest.mark.parametrize(
    "efficiency, reinforcement",
    [(-0.1, 0.1), (1.1, 0.1), (0.1, -0.1), (0.1, 1.1)],
)
def test_task_two_rejects_out_of_range_factors(efficiency, reinforcement):
    with pytest.raises(ValueError):
        simulate_design(
            efficiency_factor=efficiency,
            reinforcement_factor=reinforcement,
        )
