# GBA Lab & Cartridge SDK

A modular GameBoy Advance development environment and bare-metal SDK for unikernel diagnostic software and cartridge creation.

---

## Overview

**GBA Lab** is a low-level programming project focused on the GameBoy Advance (ARM7TDMI architecture). It pairs a bare-metal unikernel (written in C and ARM assembly) with a custom Python-based development toolkit called **Cartridge SDK**.

The SDK streamlines ROM header generation, ROM inspection, cross-compilation, and hardware emulation.

---

## Project Structure

```text
my_GBA_lab/
├── cartridge/              # Python Cartridge SDK
│   ├── cli/                # Click-based CLI entry points (hdr, build, emu)
│   ├── core/               # Core business logic (header parsing, checksums, generation)
│   └── utils/              # Binary helpers and terminal formatting utilities
├── docs/                   # SDK & GBA technical documentation
│   ├── README.md           # Documentation navigation hub
│   ├── hdr.md              # Header tool documentation (dump & gen)
│   ├── build.md            # Build pipeline & cross-toolchain documentation
│   └── emu.md              # Emulator integration documentation
├── boot/                   # Bootstrap assembly (bootstrap.S)
├── linker/                 # Linker scripts (gba.ld)
├── tests/                  # Automated unit tests for SDK and tools
├── Makefile                # Bare-metal build automation
├── pyproject.toml          # Python package configuration (Ruff, Black, Pytest)
└── requirements.txt        # Python SDK dependencies
```

---

## Cartridge SDK Quickstart

### 1. Requirements

- **Python :** 3.11 or higher
- **GBA Cross-Compiler (for bare-metal builds) :** `arm-none-eabi-gcc`, `arm-none-eabi-newlib`

### 2. Setup

Install dependencies locally:

```bash
pip install -r requirements.txt
```

For development and test dependencies:

```bash
pip install -r requirements-dev.txt
```

### 3. Basic CLI Usage

#### Inspect a ROM Header (`dump`)

Display all header metadata, Nintendo logo status, and calculated checksums in an ASCII tree:

```bash
python -m cartridge hdr dump path/to/game.gba
```

#### Generate a Valid GBA ROM (`gen`)

Inject a 192-byte compliant GBA header (including jump opcode, official Nintendo logo, metadata, and auto-computed checksum) onto a raw binary:

```bash
python -m cartridge hdr gen -b payload.bin -o output.gba -n "MY GAME"
```

### 4. Running Tests

Execute the unit test suite:

```bash
python -m unittest discover tests
```

---

## Documentation

Full SDK documentation is organized modularly under [docs/](./docs/README.md) :

- [Header Tool (`cartridge hdr`)](./docs/hdr.md) : Header layout, logo validation, and GBATEK checksum formula.
- [Build Tool (`cartridge build`)](./docs/build.md) : ARM7TDMI toolchain and GNU Make integration.
- [Emulation Tool (`cartridge emu`)](./docs/emu.md) : Hardware emulator launching and debugging.
