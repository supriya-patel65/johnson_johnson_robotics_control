# Notebooks

The analysis notebook will be added after the original Forage task instructions and code are reviewed.

Recommended workflow:
1. Load the task-provided input.
2. Confirm the expected behaviour and the operation being measured.
3. Run warm-ups followed by repeated measurements.
4. Report mean, median, standard deviation, minimum, maximum, and 95th-percentile latency.
5. Plot the distribution and compare actions only when measurements use the same conditions.

The reusable timing functions are in `src/control_diagnostics.py`. They measure Python call duration and do not directly measure hardware or end-to-end device latency.
