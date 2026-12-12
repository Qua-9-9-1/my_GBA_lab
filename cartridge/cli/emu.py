"""CLI command wrapping the ayyboy-advance emulator."""

import subprocess
import sys
from pathlib import Path

import click

PROJECT_ROOT = Path(__file__).resolve().parents[2]
EMULATOR_DIR = PROJECT_ROOT / "ayyboy"
EMULATOR_NAME = "ayydbg.exe" if sys.platform == "win32" else "ayydbg"
EMULATOR_PATH = EMULATOR_DIR / "target" / "release" / EMULATOR_NAME


@click.command(name="emu")
@click.option(
    "-r",
    "--rom",
    "rom_path",
    required=True,
    type=click.Path(exists=True, dir_okay=False),
    help="rom to emulate",
)
@click.option("-s", "--start", is_flag=True, help="automaticaly start the emulator")
@click.option(
    "-f", "--fullscreen", is_flag=True, help="start the emulator in fullscreen mode"
)
def emu_cmd(rom_path, start, fullscreen):
    """start the GBA emulator."""
    if not EMULATOR_PATH.is_file():
        raise click.ClickException(
            f"emulator not found at {EMULATOR_PATH}\n"
            f"build it first with: cargo build --release (in {EMULATOR_DIR})"
        )
    command = [str(EMULATOR_PATH), "--rom", str(Path(rom_path).resolve())]
    if start:
        command.append("--start")
    if fullscreen:
        command.append("--fullscreen")
    result = subprocess.run(command, check=False)
    sys.exit(result.returncode)
