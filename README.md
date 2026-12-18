# Johnson & Johnson Robotics Control Diagnostics

A Python portfolio project based on the **Johnson & Johnson MedTech Robotics & Controls** virtual experience hosted by Forage. It covers control-response diagnostics and a simplified design-factor simulation.

## Project contents

- **Task 1 — Control diagnostics:** repeated timing of `move_arm`, `rotate_joint`, and `adjust_grip`; comparison with the reference values in the task notebook; code-level diagnosis of the simulated blocking wait.
- **Task 2 — Design simulation:** calculation of scenario response-time and durability changes using the factors in the task model.
- **Tests:** automated checks for timing utilities, CSV export, input validation, and the design formulas.
- **Report:** concise technical notes on findings, assumptions, and limitations.

## Repository structure

```text
.
├── README.md
├── requirements.txt
├── data/
│   └── README.md
├── notebooks/
│   ├── Control_System_Diagnostic_Notebook.ipynb
│   ├── Robotic_Arm_Design_Simulation.ipynb
│   └── README.md
├── reports/
│   ├── Diagnostic_Report.md
│   └── README.md
├── src/
│   ├── __init__.py
│   ├── control_diagnostics.py
│   └── robotic_arm_simulation.py
└── tests/
    └── test_control_diagnostics.py
```

## Setup

Python 3.10 or newer is recommended.

```bash
git clone https://github.com/supriya-patel65/johnson_johnson_robotics_control.git
cd johnson_johnson_robotics_control
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install packages:

```bash
pip install -r requirements.txt
```

## Run the notebooks

Open Jupyter from the repository root:

```bash
jupyter notebook
```

Run the Task 1 notebook to collect baseline response-time measurements. Run the Task 2 notebook to calculate and visualize the design-factor scenario. The notebooks export their results into `data/`.

## Run automated tests

```bash
python -m pytest
```

## Technical note

The Forage starter Task 1 notebook models command delays with `time.sleep`. In particular, its `rotate_joint` branch contains an explicit 0.15-second blocking wait. The starter's arithmetic `optimized_command` helper scales the displayed result after the original function has already run; it does not actually make command execution faster. The project calls out this distinction so that projected values are not confused with measured timings.

Task 2 uses a simplified mathematical model:
- response time = baseline × (1 − efficiency factor)
- durability score = baseline × (1 + reinforcement factor)

These calculations are educational scenario projections, not physical validation.

## Data integrity

Measured timing CSVs and selected design-scenario outputs are generated when you run the notebooks. No fabricated benchmark measurements or claimed hardware results are committed as if they were observed.

## Disclaimer

This is an educational portfolio project based on a virtual experience. It is not an actual Johnson & Johnson engineering deliverable, a clinical device, or a validated surgical robotic control system.
