# Cartridge Emulation Tool (`cartridge emu`)

The **Emulation Tool** provides convenient launching and hardware observation using GameBoy Advance emulators.

---

## 1. Recommended Emulators

### `ayyboy-advance` (Hardware Diagnostic & Observation)
A custom GBA emulator written in Rust specifically adapted for hardware inspection and debugging:
- **Repository :** [github.com/YannMagnin/ayyboy-advance](https://github.com/YannMagnin/ayyboy-advance)
- **Features :**
  - Live CPU register observation (R0-R12, SP, LR, PC, CPSR).
  - Peripheral state inspection (`REG_DISPCNT`, `REG_DISPSTAT`, Timers, DMA).
  - VRAM, background, sprite, and palette visualizer.
  - Interactive disassembler with breakpoints.
- **Requirement :** Requires an official GBA BIOS dump to build and run.

### `mgba` (Alternative / General Purpose)
- Modern, fast, and feature-complete open-source GBA emulator with built-in GDB stub support.

---

## 2. CLI Usage

```bash
python -m cartridge.cli.entry emu [OPTIONS]
```

### Options:
- `-r, --rom PATH` : Path to `.gba` ROM file [required].
- `-s, --start` : Automatically start execution upon launch.
- `-f, --fullscreen` : Launch in full-screen mode.
