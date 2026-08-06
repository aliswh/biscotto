![biscotto cookie icon](icon160.png)

# Biscotto Cookiecutter

![biscotto cookie icon](icon.png) *Biscotto* ![biscotto cookie icon](icon.png) is a `cookiecutter` template for Python research and ML projects with:

- `uv` for environment and dependency management
- Python `3.11`
- `PyTorch`, `Hugging Face`, `vllm`, `seaborn`, `marimo`, `visidata`
- Git and Datalad / git-annex project workflow
- `pre-commit` with `isort` and `Ruff`
- A notebook, scripts, plots, docs, and private notes structure

## Bootstrap a New Project with Biscotto ![biscotto cookie icon](icon.png)

Create a new project from this template: 

```bash
cookiecutter /path/to/biscotto
```

Then enter the generated project and finish setup:

```bash
cd <your-project-slug>
```

The post-generation hook attempts to bootstrap the generated project
automatically. If you need to rerun bootstrap manually:

```bash
./scripts/bootstrap.sh
```

See the generated project's `README.md` for the exact bootstrap and
dataset-initialization details.

## Guide

- `uv`: manages the Python environment and dependencies. Example: `uv sync`.
- `datalad` / `git-annex`: manages the project as a dataset with large-file support. Example: `git annex whereis <filename>`.
- `pre-commit`: installs and runs repository checks before commits. Example: `uv run pre-commit run --all-files`.
- `isort`: keeps imports ordered consistently through pre-commit.
- `Ruff`: handles linting and formatting through pre-commit.
- `PyTorch`: core tensor and model runtime for training and inference code.
- Hugging Face: `transformers`, `datasets`, `huggingface-hub`, and `accelerate` for model, dataset, and training workflows.
- `vllm`: high-throughput LLM inference serving and experimentation.
- `seaborn`: fast statistical plotting. Example: use it in notebooks for exploratory figures.
- `marimo`: notebook environment for reproducible Python exploration, an alternative to Jupyter notebooks. Example: `uv run marimo edit notebooks/exploration.py`.
- `visidata`: terminal data exploration for CSV/TSV and similar files. Example: `uv run vd data/<file>.csv`.

## Template Contents

- `cookiecutter.json`: template variables
- `hooks/post_gen_project.py`: post-generation bootstrap hook
- `{{ cookiecutter.project_slug }}/`: generated project skeleton
- Generated `docs/` includes `PROJECT_METADATA.md` (PI, collaborators, grants),
  `DMP.md` (Data Management Plan / data-provenance packing list), and a private
  `docs/notes/` folder that is git-ignored by default
- Generated `.vscode/settings.json`: ruff as formatter/linter, pytest config,
  and the `.venv` interpreter, so a fresh VSCode setup matches the project
