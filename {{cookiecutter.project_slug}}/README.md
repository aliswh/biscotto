![biscotto cookie icon](icon160.png)

# {{cookiecutter.project_name}}

{{cookiecutter.project_description}}

## Stack

- Python {{cookiecutter.python_version}}
- `uv`
- PyTorch
- Hugging Face (`transformers`, `datasets`, `huggingface-hub`, `accelerate`)
- `vllm` on supported Linux platforms
- `seaborn`
- `marimo`
- `visidata`
- Git with Datalad / git-annex

## Quick Start

The post-generation hook attempts to initialize the project automatically: ![biscotto cookie icon](icon.png)
If you
need to rerun bootstrap or complete setup manually, use:

```bash
./scripts/bootstrap.sh
```

Manual equivalent:

```bash
datalad create --force -c text2git .
uv sync
source .venv/bin/activate
uv run pre-commit install
```

If you need Hugging Face Hub access for models or datasets, verify your login:

```bash
uv run hf auth whoami
```

## Setup

1. Install Python {{cookiecutter.python_version}}.
2. Install `uv`: <https://docs.astral.sh/uv/>
3. Install Datalad and git-annex.
4. Initialize the project dataset:

```bash
datalad create --force -c text2git .
```

5. Create the environment and install dependencies:

```bash
uv sync
```

6. Install Git hooks:

```bash
uv run pre-commit install
uv run pre-commit run --all-files
```

## Working Conventions

- Put importable code in `{{cookiecutter.package_name}}/`.
- Keep reusable helpers under `{{cookiecutter.package_name}}/utils`.
- Use `notebooks/` for `marimo` notebooks, not legacy `.ipynb` by default.
- Keep command-line entry points and one-off automation in `scripts/`.
- Use `data/` for datasets, model artifacts, and other large files that should be
  managed with Datalad / git-annex rather than ignored by Git.
- Use `visidata` for fast terminal inspection of tabular files before writing
  one-off analysis code.
- Save rendered figures in `plots/`.
- Save exported tables, figures, reports, and experiment artifacts in `results/`.
- Put project-facing documentation in `docs/`.
- Fill in `docs/PROJECT_METADATA.md` (PI, collaborators, grants) and keep the
  `docs/DMP.md` data-management plan up to date as data provenance changes.
- Keep private project notes in `docs/notes/`; that directory is git-ignored except for its README.

## Datalad / git-annex

Initialize the project dataset:

```bash
datalad create --force -c text2git .
```

Check where annexed content lives:

```bash
git annex whereis <filename>
```

Inspect tabular data quickly from the terminal:

```bash
uv run vd data/<file>.csv
```

This template assumes the project is a Datalad dataset from the start. Then add
or save data through Datalad instead of hiding `data/` in `.gitignore`. That
keeps git-annex pointer files in Git while storing the payload in annexed
content as intended.

Package code should access project assets through shared path helpers instead of
fragile relative paths. See `{{cookiecutter.package_name}}/utils/dataio.py`
for `data_dir()`, `datasets_dir()`, and `models_dir()`.

The helper script below wraps the `whereis` call:

```bash
./scripts/datalad_whereis.sh path/to/file
```

If you need Hugging Face Hub access, bootstrap checks it for you. To retry
manually:

```bash
uv run hf auth whoami
uv run hf auth login
```


## Dependency Notes

- `torch` can require platform-specific install choices, especially on macOS and Apple Silicon.
- `vllm` is included only on Linux by default because its dependency stack does not install cleanly on macOS.
- If the default `uv sync` resolution is not appropriate for your machine, adjust those package pins before first install.
- Keep the general project metadata in `pyproject.toml`; use `uv add ...` for changes instead of hand-editing dependency lists when possible.

## Notebook Workflow

Launch the starter notebook:

```bash
uv run marimo edit notebooks/exploration.py
```

Export or run it headlessly as needed:

```bash
uv run marimo run notebooks/exploration.py
```

## Layout

```text
{{cookiecutter.package_name}}/
  metrics/
  modeling/
  tests/
  training/
  utils/
notebooks/
scripts/
data/
results/
plots/
docs/
  PROJECT_METADATA.md
  DMP.md
  containers/
  notes/
```
