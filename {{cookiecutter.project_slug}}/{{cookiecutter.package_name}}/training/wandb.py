import importlib.metadata
import os
from collections.abc import Callable
from pathlib import Path

import wandb

from {{cookiecutter.package_name}}.utils.dataio import project_root


def init_run(
    project: str | None = None,
    name: str | None = None,
    config: dict | None = None,
    tags: list[str] | None = None,
    notes: str | None = None,
    dir: str | Path | None = None,
) -> wandb.sdk.wandb_run.Run:
    dir = Path(dir) if dir else project_root() / "wandb"
    dir.mkdir(parents=True, exist_ok=True)

    run = wandb.init(
        project=project or os.environ.get("WANDB_PROJECT", os.getcwd()),
        name=name,
        config=config,
        tags=tags,
        notes=notes,
        dir=str(dir),
    )
    return run


class WandbLogger:
    def __init__(
        self,
        project: str | None = None,
        name: str | None = None,
        config: dict | None = None,
        tags: list[str] | None = None,
        notes: str | None = None,
    ):
        self.run = init_run(
            project=project,
            name=name,
            config=config,
            tags=tags,
            notes=notes,
        )

        pkg = importlib.metadata.packages_distributions()
        self._logged_requirements = False

    def log(self, metrics: dict, step: int | None = None) -> None:
        self.run.log(metrics, step=step)

    def log_requirements(self) -> None:
        if not self._logged_requirements:
            self.run.log_code(root=str(project_root()))
            self._logged_requirements = True

    def watch(self, model, **kwargs) -> None:
        self.run.watch(model, **kwargs)

    def finish(self) -> None:
        self.run.finish()

    def __enter__(self):
        return self

    def __exit__(self, *args) -> None:
        self.finish()
