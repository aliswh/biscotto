from __future__ import annotations

from pathlib import Path


def project_root() -> Path:
    """Return the repository root from inside the package."""
    return Path(__file__).resolve().parents[2]


def data_dir() -> Path:
    """Return the project's top-level data directory."""
    return project_root() / "data"


def datasets_dir() -> Path:
    """Return the directory for datasets and raw data assets."""
    return data_dir() / "datasets"


def models_dir() -> Path:
    """Return the directory for model weights, checkpoints, and artifacts."""
    return data_dir() / "models"
