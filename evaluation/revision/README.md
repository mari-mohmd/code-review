# Analyses added for the camera-ready version

Add this folder to the tool repository under `evaluation/revision/` before submitting:
the paper says all scripts and labels are in `evaluation/`.

- `magiclint.py`, `magic_*.json` — linters with magic-value checks enabled (Ruff PLR2004, Pylint magic_value). Count only codes PLR2004 / R2004; the JSON also holds syntax errors.
- `ci.py` — validation-only bootstrap intervals and overlap figures.
- `sample_lint.py`, `linter_labels.csv` — linter messages labelled with the rubric (all pyflakes; 50 each Ruff and Pylint, seed 2028). Labels by a single AI rater (Claude).
  Rule: unused code, bare except, deprecated calls, undefined names = A; style and refactoring suggestions, legacy syntax errors = N; repeats = R.

Scripts expect `WORK` to point at a directory holding `dl/{tool,pandapower,dronekit}`, `venv/` and `work/`.
Versions: pyflakes 4.0.3, Ruff 0.16.8, Pylint 4.1.3.

Correction to `evaluation/EVALUATION.md`: the defect table misses one validation-sample defect.
dronekit 789c4e7d uses `math` without importing it (fixed in 5c692fe, 11 days later);
reported by pyflakes and Pylint, not by IntentCheck or Ruff. Total is 13 defects, not 12.
