"""CLI command wrapping the GNU Make build of the GBA ROM."""

import shutil
import subprocess
import sys
from pathlib import Path

import click

PROJECT_ROOT = Path(__file__).resolve().parents[2]


@click.command(name="build")
def build_cmd():
    """build abstraction."""
    make = shutil.which("make")
    if make is None:
        raise click.ClickException("'make' not found in PATH, please install GNU Make")
    result = subprocess.run(
        [make, "-C", str(PROJECT_ROOT), f"PYTHON={sys.executable}"],
        check=False,
    )
    sys.exit(result.returncode)
