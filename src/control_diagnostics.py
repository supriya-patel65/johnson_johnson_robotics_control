"""Small, reusable timing utilities for control-action diagnostics.

This module measures Python call duration. It does not simulate or control
robot hardware. Use only with the software operation supplied by the task.
"""
from __future__ import annotations

import csv
import math
import statistics
import time
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Any


def benchmark_callable(
    operation: Callable[[], Any],
    *,
    iterations: int = 100,
    warmup: int = 10,
) -> list[float]:
    """Run an operation repeatedly and return durations in milliseconds.

    Warm-up executions are excluded from the measurements. The operation's
    return value is ignored. Exceptions are allowed to propagate so failed
    calls are not silently counted as successful measurements.
    """
    if not callable(operation):
        raise TypeError("operation must be callable")
    if isinstance(iterations, bool) or not isinstance(iterations, int) or iterations < 1:
        raise ValueError("iterations must be a positive integer")
    if isinstance(warmup, bool) or not isinstance(warmup, int) or warmup < 0:
        raise ValueError("warmup must be a non-negative integer")

    for _ in range(warmup):
        operation()

    durations_ms: list[float] = []
    for _ in range(iterations):
        start = time.perf_counter_ns()
        operation()
        end = time.perf_counter_ns()
        durations_ms.append((end - start) / 1_000_000)

    return durations_ms


def _percentile_nearest_rank(values: list[float], percentile: float) -> float:
    """Calculate a percentile using the nearest-rank method."""
    ordered = sorted(values)
    rank = max(1, math.ceil(percentile * len(ordered)))
    return ordered[rank - 1]


def summarize_timings(durations_ms: list[float]) -> dict[str, float | int]:
    """Summarise a non-empty list of durations in milliseconds."""
    if not durations_ms:
        raise ValueError("durations_ms must contain at least one measurement")
    if any(not math.isfinite(value) or value < 0 for value in durations_ms):
        raise ValueError("durations must be finite, non-negative numbers")

    return {
        "samples": len(durations_ms),
        "mean_ms": statistics.fmean(durations_ms),
        "median_ms": statistics.median(durations_ms),
        "std_dev_ms": statistics.stdev(durations_ms) if len(durations_ms) > 1 else 0.0,
        "min_ms": min(durations_ms),
        "max_ms": max(durations_ms),
        "p95_ms": _percentile_nearest_rank(durations_ms, 0.95),
    }


def benchmark_actions(
    actions: Mapping[str, Callable[[], Any]],
    *,
    iterations: int = 100,
    warmup: int = 10,
) -> list[dict[str, str | float | int]]:
    """Benchmark named actions and return one summary row per action."""
    if not actions:
        raise ValueError("actions must contain at least one named operation")

    rows: list[dict[str, str | float | int]] = []
    for name, operation in actions.items():
        if not isinstance(name, str) or not name.strip():
            raise ValueError("action names must be non-empty strings")
        timings = benchmark_callable(
            operation,
            iterations=iterations,
            warmup=warmup,
        )
        rows.append({"action": name, **summarize_timings(timings)})
    return rows


def write_results_csv(
    rows: list[dict[str, str | float | int]],
    output_path: str | Path,
) -> Path:
    """Write benchmark summary rows to a CSV file and return its path."""
    if not rows:
        raise ValueError("rows must contain at least one result")
    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = list(rows[0].keys())
    if any(list(row.keys()) != fieldnames for row in rows):
        raise ValueError("all result rows must have the same columns")

    with destination.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    return destination
