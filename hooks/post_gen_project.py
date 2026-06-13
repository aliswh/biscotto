from __future__ import annotations

from pathlib import Path
import shutil
import subprocess


def run(cmd: list[str]) -> bool:
    try:
        subprocess.run(cmd, check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print(f"warning: could not run {' '.join(cmd)}")
        return False


def bootstrap() -> bool:
    script = Path("scripts/bootstrap.sh")
    if not script.exists():
        print("warning: bootstrap script is missing")
        return False
    return run([str(script)])


def main() -> None:
    print("project generated")
    has_datalad = shutil.which("datalad") is not None
    has_uv = shutil.which("uv") is not None

    if not has_datalad:
        print("warning: datalad is required for this template but is not installed")
    if not has_uv:
        print("warning: uv is required for this template but is not installed")

    if not has_datalad or not has_uv:
        print("next steps:")
        print("  1. install datalad and uv")
        print("  2. rerun ./scripts/bootstrap.sh")
        return

    if bootstrap():
        print("bootstrap finished")
        return

    print("next steps:")
    print("  1. install datalad and uv if needed")
    print("  2. rerun ./scripts/bootstrap.sh")


if __name__ == "__main__":
    main()
