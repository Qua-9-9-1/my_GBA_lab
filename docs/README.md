# Cartridge SDK Documentation Hub

Welcome to the **Cartridge SDK** technical documentation. This directory provides detailed guides, references, and specifications for each component of the SDK.

---

## Documentation Structure

Each documentation file corresponds directly to a specific tool or module in the SDK:

| Tool / Module | File | Description | Status |
|---|---|---|---|
| **Header Tool** | [hdr.md](./hdr.md) | GBA Cartridge header inspection (`dump`) and generation (`gen`), GBATEK header format, Nintendo logo, checksum algorithm. | **Active / Implemented** |
| **Build Tool** | [build.md](./build.md) | Build orchestration (`cartridge build`), GNU Make abstraction, `arm-none-eabi-*` cross-compiler pipeline, and linker script layout (`gba.ld`). | **In Progress** |
| **Emulation Tool** | [emu.md](./emu.md) | Emulator management (`cartridge emu`), integration with `ayyboy-advance` and `mgba` for hardware observation. | **In Progress** |

---

## Architectural Philosophy

The SDK strictly enforces a **Clean Architecture** with separation of concerns:

1. **CLI Layer (`cartridge/cli/`) :** Handles user interface and command-line arguments using [Click](https://click.palletsprojects.com/). Contains **no** business logic or direct binary calculations.
2. **Core Layer (`cartridge/core/`) :** Implements the pure domain logic (binary packing, byte verification, GBATEK mathematical checksums, header parsing). Fully decoupled from the terminal and UI.
3. **Utils Layer (`cartridge/utils/`) :** Provides reusable helper functions for binary alignment, endianness conversions, and ANSI terminal tree formatting.
