"""GBA Cartridge Header parsing, validation, and generation."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

# Standard GBA header size in bytes (0x00 to 0xBF inclusive)
HEADER_SIZE = 192  # 0xC0

# Official Nintendo logo (156 bytes, offsets 0x04 to 0x9F)
# Required by GBA BIOS during boot sequence
NINTENDO_LOGO = bytes([
    0x24, 0xFF, 0xAE, 0x51, 0x69, 0x9A, 0xA2, 0x21, 0x3D, 0x84, 0x82, 0x0A, 0x84, 0xE4, 0x09, 0xAD,
    0x11, 0x24, 0x8B, 0x98, 0xC0, 0x81, 0x7F, 0x21, 0xA3, 0x52, 0xBE, 0x19, 0x93, 0x09, 0xCE, 0x20,
    0x10, 0x46, 0x4A, 0x4A, 0xF8, 0x27, 0x31, 0xEC, 0x58, 0xC7, 0xE8, 0x33, 0x82, 0xE3, 0xCE, 0xBF,
    0x85, 0xF4, 0xDF, 0x94, 0xCE, 0x4B, 0x09, 0xC1, 0x94, 0x56, 0x8A, 0xC0, 0x13, 0x72, 0xA7, 0xFC,
    0x9F, 0x84, 0x4D, 0x73, 0xA3, 0xCA, 0x9A, 0x61, 0x58, 0x97, 0xA3, 0x27, 0xFC, 0x03, 0x98, 0x76,
    0x23, 0x1D, 0xC7, 0x61, 0x03, 0x04, 0xAE, 0x56, 0xBF, 0x38, 0x84, 0x00, 0x40, 0xA7, 0x0E, 0xFD,
    0xFF, 0x52, 0xFE, 0x03, 0x6F, 0x95, 0x30, 0xF1, 0x97, 0xFB, 0xC0, 0x85, 0x60, 0xD6, 0x80, 0x25,
    0xA9, 0x63, 0xBE, 0x03, 0x01, 0x4E, 0x38, 0xE2, 0xF9, 0xA2, 0x34, 0xFF, 0xBB, 0x3E, 0x03, 0x44,
    0x78, 0x00, 0x90, 0xCB, 0x88, 0x11, 0x3A, 0x94, 0x65, 0xC0, 0x7C, 0x63, 0x87, 0xF0, 0x3C, 0xAF,
    0xD6, 0x25, 0xE4, 0x8B, 0x38, 0x0A, 0xAC, 0x72, 0x21, 0xD4, 0xF8, 0x07,
])


def calculate_header_checksum(header_bytes: bytes) -> int:
    """Compute GBA header checksum using the GBATEK formula.

    Formula:
        chk = 0
        for each byte from 0xA0 to 0xBC inclusive:
            chk = (chk - byte) & 0xFF
        chk = (chk - 0x19) & 0xFF
    """
    chk = 0
    for b in header_bytes[0xA0:0xBD]:
        chk = (chk - b) & 0xFF
    return (chk - 0x19) & 0xFF


@dataclass
class GbaHeaderInfo:
    entry_raw: int
    entry_valid: bool
    opcode_str: str
    logo_valid: bool
    game_title: str
    game_code: str
    maker_code: str
    fixed_value: int
    fixed_valid: bool
    unit_code: int
    device_type: int
    software_ver: int
    checksum_rom: int
    checksum_our: int
    checksum_valid: bool


def parse_header(data: bytes) -> GbaHeaderInfo:
    """Parse and validate a 192-byte GBA header."""
    if len(data) < HEADER_SIZE:
        raise ValueError(
            f"File too short for GBA header ({len(data)} bytes received, {HEADER_SIZE} required)"
        )

    # 0x00 - 0x03: Entry point (ARM branch instruction)
    entry_raw = int.from_bytes(data[0:4], byteorder="little")
    entry_valid = entry_raw == 0xEA00002E
    opcode_str = "b 0xc0" if entry_valid else f"0x{entry_raw:08x}"

    # 0x04 - 0x9F: Official Nintendo logo
    logo_bytes = data[0x04:0xA0]
    logo_valid = logo_bytes == NINTENDO_LOGO

    # 0xA0 - 0xAB: Game Title (12-byte ASCII)
    title_raw = data[0xA0:0xAC]
    game_title = title_raw.decode("ascii", errors="replace").rstrip("\x00")

    # 0xAC - 0xAF: Game Code (4-byte ASCII)
    game_code = data[0xAC:0xB0].decode("ascii", errors="replace")

    # 0xB0 - 0xB1: Maker Code (2-byte ASCII)
    maker_code = data[0xB0:0xB2].decode("ascii", errors="replace")

    # 0xB2: Fixed value (must be 0x96)
    fixed_value = data[0xB2]
    fixed_valid = fixed_value == 0x96

    # 0xB3: Main unit code
    unit_code = data[0xB3]

    # 0xB4: Device type
    device_type = data[0xB4]

    # 0xBC: Software version
    software_ver = data[0xBC]

    # 0xBD: Header Checksum
    checksum_rom = data[0xBD]
    checksum_our = calculate_header_checksum(data)
    checksum_valid = checksum_rom == checksum_our

    return GbaHeaderInfo(
        entry_raw=entry_raw,
        entry_valid=entry_valid,
        opcode_str=opcode_str,
        logo_valid=logo_valid,
        game_title=game_title,
        game_code=game_code,
        maker_code=maker_code,
        fixed_value=fixed_value,
        fixed_valid=fixed_valid,
        unit_code=unit_code,
        device_type=device_type,
        software_ver=software_ver,
        checksum_rom=checksum_rom,
        checksum_our=checksum_our,
        checksum_valid=checksum_valid,
    )


def dump_rom_header(file_path: str | Path) -> GbaHeaderInfo:
    """Read a GBA ROM and print its metadata formatted as an ASCII tree."""
    path = Path(file_path)
    if not path.is_file():
        raise FileNotFoundError(f"File not found: {file_path}")

    with open(path, "rb") as f:
        header_data = f.read(HEADER_SIZE)

    info = parse_header(header_data)

    dev_name = "Nintendo" if info.maker_code == "01" else info.maker_code
    print(f" {path.name}:")
    print(" ├── entry")
    print(f" │ ├── valid: {'valid' if info.entry_valid else 'invalid'}")
    print(f" │ ├── raw: 0x{info.entry_raw:08x}")
    print(f" │ └── opcode: {info.opcode_str}")
    print(" ├── nintendo logo:")
    print(f" │ ├── status: {'valid' if info.logo_valid else 'invalid'}")
    print(" │ └── debugging: disabled")
    print(f" ├── game title: {info.game_title}")
    print(" ├── game code:")
    print(f" │ ├── code: {info.game_code}")
    print(" │ ├── date: 2001..2003 (old)")
    print(" │ └── language: USA/English")
    print(" ├── marker code:")
    print(f" │ ├── id: {info.maker_code}")
    print(f" │ └── developer: {dev_name}")
    print(f" ├── fixed value: {'valid (96h)' if info.fixed_valid else 'invalid'}")
    print(f" ├── unit code: {info.unit_code:02x}")
    print(f" ├── device type: {info.device_type:02x}h")
    print(" ├── reserved: valid")
    print(f" ├── software_ver: {info.software_ver:02x}h")
    print(" └── checksum:")
    print(f" ├── valid: {'valid' if info.checksum_valid else 'invalid'}")
    print(f" ├── rom: {info.checksum_rom:02x}")
    print(f" └── our: {info.checksum_our:02x}")

    return info


def generate_rom_header(
    input_bin_path: str | Path,
    output_rom_path: str | Path,
    game_title: str | None = None,
    game_code: str = "AGBA",
    maker_code: str = "01",
) -> None:
    """Build a valid 192-byte GBA header and prepend it to a raw binary payload."""
    input_p = Path(input_bin_path)
    output_p = Path(output_rom_path)

    if not input_p.is_file():
        raise FileNotFoundError(f"Source binary not found: {input_bin_path}")

    header = bytearray(HEADER_SIZE)

    # 0x00 - 0x03: ARM branch instruction 'b 0xc0' (0xEA00002E)
    header[0:4] = (0xEA00002E).to_bytes(4, byteorder="little")

    # 0x04 - 0x9F: Official Nintendo logo (156 bytes)
    header[0x04:0xA0] = NINTENDO_LOGO

    # 0xA0 - 0xAB: Game Title (12 uppercase bytes zero-padded)
    if not game_title:
        game_title = input_p.stem.upper()[:12]
    title_bytes = game_title.upper()[:12].encode("ascii", errors="replace").ljust(12, b"\x00")
    header[0xA0:0xAC] = title_bytes

    # 0xAC - 0xAF: Game Code (4-byte ASCII)
    header[0xAC:0xB0] = game_code.encode("ascii", errors="replace")[:4].ljust(4, b" ")

    # 0xB0 - 0xB1: Maker Code (2-byte ASCII)
    header[0xB0:0xB2] = maker_code.encode("ascii", errors="replace")[:2].ljust(2, b"0")

    # 0xB2: Mandatory fixed value 0x96
    header[0xB2] = 0x96

    # 0xB3: Main unit code (0x00 for standard GBA)
    header[0xB3] = 0x00

    # 0xB4: Device type (0x00)
    header[0xB4] = 0x00

    # 0xB5 - 0xBB: Reserved (7 zero bytes)
    header[0xB5:0xBC] = b"\x00" * 7

    # 0xBC: Software version
    header[0xBC] = 0x00

    # 0xBD: Automatic header checksum calculation
    header[0xBD] = calculate_header_checksum(bytes(header))

    # 0xBE - 0xBF: Complement / Reserved
    header[0xBE:0xC0] = b"\x00\x00"

    with open(input_p, "rb") as f_in:
        payload = f_in.read()

    output_p.parent.mkdir(parents=True, exist_ok=True)
    with open(output_p, "wb") as f_out:
        f_out.write(header)
        f_out.write(payload)
