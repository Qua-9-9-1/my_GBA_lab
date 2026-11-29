"""Binary manipulation helpers for GBA ROMs and assets."""

from __future__ import annotations


def align_offset(offset: int, alignment: int) -> int:
    """Align a memory offset to the next power-of-two boundary."""
    return (offset + (alignment - 1)) & ~(alignment - 1)


def pack_u16(val: int) -> bytes:
    """Pack an unsigned 16-bit integer as little-endian bytes."""
    return val.to_bytes(2, byteorder="little")


def pack_u32(val: int) -> bytes:
    """Pack an unsigned 32-bit integer as little-endian bytes."""
    return val.to_bytes(4, byteorder="little")
