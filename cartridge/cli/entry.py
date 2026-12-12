"""Main CLI entrypoint for cartridge SDK."""

import sys


def main():
    try:
        import click
    except ImportError:
        sys.stderr.write(
            "Error: Required dependency 'click' is not installed.\n"
            "Please install dependencies using: pip install -r requirements.txt\n"
        )
        return 1

    from cartridge.cli.build import build_cmd
    from cartridge.cli.emu import emu_cmd
    from cartridge.cli.hdr import hdr_group

    @click.group()
    @click.version_option(package_name="cartridge-sdk")
    def cli():
        """Cartridge SDK CLI entry.

        A unified development toolkit for GameBoy Advance unikernel and ROM tooling.
        """

    cli.add_command(hdr_group, name="hdr")
    cli.add_command(build_cmd, name="build")
    cli.add_command(emu_cmd, name="emu")
    cli()
    return 0


if __name__ == "__main__":
    sys.exit(main())
