"""Core business logic for Cartridge SDK."""

from cartridge.core.hdr import (
    HEADER_SIZE,
    NINTENDO_LOGO,
    GbaHeaderInfo,
    calculate_header_checksum,
    dump_rom_header,
    generate_rom_header,
    parse_header,
)

__all__ = [
    "HEADER_SIZE",
    "NINTENDO_LOGO",
    "GbaHeaderInfo",
    "calculate_header_checksum",
    "parse_header",
    "dump_rom_header",
    "generate_rom_header",
]
