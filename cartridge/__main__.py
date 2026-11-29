"""Entrypoint when executing cartridge module directly: python -m cartridge."""

import sys
from cartridge.cli.entry import main

if __name__ == "__main__":
    sys.exit(main())
