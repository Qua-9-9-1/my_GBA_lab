# Cartridge Header Tool (`cartridge hdr`)

The **Header Tool** is responsible for reading, verifying, and forging valid GameBoy Advance cartridge headers.

---

## 1. Context & Hardware Requirements

When a GameBoy Advance is powered on, the hardware does not jump directly to user code. Instead, the internal 4 KB **GBA BIOS** executes first:
1. It checks for cartridge presence.
2. It verifies the validity of the **192-byte cartridge header** (`0x00` to `0xBF`).
3. It performs a bitwise comparison of the **Nintendo Logo** against a copy hardcoded in the BIOS.
4. It calculates the **Header Checksum** and verifies it against byte `0xBD`.
5. If and only if the header passes all checks, the BIOS executes a jump to address `0x08000000` (the start of cartridge ROM), where the first instruction must jump past the header (`b 0xc0`).

If the header is corrupt or non-compliant, the console will freeze on the boot screen.

---

## 2. Header Memory Layout (GBATEK Specification)

The header occupies the first 192 bytes (`0xC0` bytes) of the cartridge ROM:

| Offsets | Size | Name | Description |
|---|---|---|---|
| `0x00 - 0x03` | 4 bytes | Entry Point | ARM 32-bit branch instruction: `b 0xc0` (`0xEA00002E`). Jumps past the header to code at `0xC0`. |
| `0x04 - 0x9F` | 156 bytes | Nintendo Logo | Compressed bitmap of the official Nintendo logo. Verified by BIOS. |
| `0xA0 - 0xAB` | 12 bytes | Game Title | Uppercase ASCII string, zero-padded. |
| `0xAC - 0xAF` | 4 bytes | Game Code | 4 ASCII characters identifying the game and target language/region. |
| `0xB0 - 0xB1` | 2 bytes | Maker Code | 2 ASCII characters (e.g., `01` for Nintendo). |
| `0xB2` | 1 byte | Fixed Value | Must be `0x96` (mandatory requirement of the GBA BIOS). |
| `0xB3` | 1 byte | Main Unit Code | `0x00` for standard GBA. |
| `0xB4` | 1 byte | Device Type | `0x00` (normal cartridge). |
| `0xB5 - 0xBB` | 7 bytes | Reserved | Must be initialized to zeros (`0x00`). |
| `0xBC` | 1 byte | Software Version | Typically `0x00`. |
| `0xBD` | 1 byte | Header Checksum | Two's complement sum minus `0x19` of bytes `0xA0` to `0xBC`. |
| `0xBE - 0xBF` | 2 bytes | Reserved / Global Checksum | Reserved, typically `0x0000`. |

---

## 3. Header Checksum Algorithm

The header checksum is computed strictly over bytes `0xA0` to `0xBC` using the GBATEK formula:

```python
checksum = 0
for byte in header[0xA0:0xBD]:
    checksum = (checksum - byte) & 0xFF
checksum = (checksum - 0x19) & 0xFF
```

---

## 4. CLI Commands

### 4.1. Inspecting Headers: `cartridge hdr dump`

Inspects one or more `.gba` ROM files and displays their header details in an ASCII tree:

```bash
python -m cartridge.cli.entry hdr dump path/to/game.gba
```

#### Example Output:

```text
 super_mario_world_super_2.gba:
 ├── entry
 │ ├── valid: valid
 │ ├── raw: 0xea00002e
 │ └── opcode: b 0xc0
 ├── nintendo logo:
 │ ├── status: valid
 │ └── debugging: disabled
 ├── game title: SUPER MARIOB
 ├── game code:
 │ ├── code: AA2E
 │ ├── date: 2001..2003 (old)
 │ └── language: USA/English
 ├── marker code:
 │ ├── id: 01
 │ └── developer: Nintendo
 ├── fixed value: valid (96h)
 ├── unit code: 00
 ├── device type: 00h
 ├── reserved: valid
 ├── software_ver: 00h
 └── checksum:
 ├── valid: valid
 ├── rom: 8e
 └── our: 8e
```

### 4.2. Generating Headers: `cartridge hdr gen`

Prepend a compliant 192-byte header to a raw compiled binary payload to create a runnable GBA ROM:

```bash
python -m cartridge.cli.entry hdr gen -b input.bin -o output.gba [-n "GAME_NAME"]
```

#### Options:
- `-b, --binary FILE` : Source binary file (compiled machine code) [required].
- `-o, --output FILE` : Output ROM path [required].
- `-n, --name TEXT` : Game title embedded in the header (default: filename).
