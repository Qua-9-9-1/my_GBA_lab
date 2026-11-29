"""CLI commands for GBA cartridge header inspection and generation."""

from pathlib import Path
import click
from cartridge.core.hdr import dump_rom_header, generate_rom_header


@click.group(name="hdr")
def hdr_group():
    """Cartridge header interface."""


@hdr_group.command(name="dump")
@click.argument("gba_files", nargs=-1, type=click.Path(exists=True))
def dump_cmd(gba_files):
    """dump / display cartridge header information."""
    if not gba_files:
        click.echo("Usage: cartridge hdr dump [OPTIONS] [GBA_FILES]...")
        return
    for gba_file in gba_files:
        try:
            dump_rom_header(gba_file)
        except Exception as e:
            click.echo(f"Error reading {gba_file}: {e}", err=True)


@hdr_group.command(name="gen")
@click.option(
    "-b",
    "--binary",
    "binary_file",
    required=True,
    type=click.Path(exists=True),
    help="input binary file [required]",
)
@click.option(
    "-o",
    "--output",
    "output_file",
    required=True,
    type=click.Path(),
    help="ouput filename [required]",
)
@click.option(
    "-n",
    "--name",
    "internal_name",
    default=None,
    help="internal cartridge name (default: filename)",
)
def gen_cmd(binary_file, output_file, internal_name):
    """header generation."""
    try:
        generate_rom_header(
            input_bin_path=binary_file,
            output_rom_path=output_file,
            game_title=internal_name,
        )
        click.echo(f"Successfully generated GBA ROM: {output_file}")
    except Exception as e:
        click.echo(f"Error generating ROM: {e}", err=True)
