# Package Layout

This directory contains the importable Python code for {{cookiecutter.project_name}}.

## Folders

- `metrics/`: metric implementations, evaluation wrappers, and scoring helpers.
- `modeling/`: model definitions, loading code, inference logic, and model-adjacent utilities.
- `tests/`: package-level tests and test helpers.
- `training/`: training loops, trainers, optimization code, and experiment-running logic.
- `utils/`: shared helpers that do not belong to a single domain. This includes
  `utils/dataio.py` for paths into `data/`.
