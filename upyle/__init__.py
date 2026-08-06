"""upyle — pure-Python OMF→MZ+LE linker for i386/DOS extender binaries.

Takes 32-bit OMF .obj files (from `nasm -f obj`) plus a PMODE/W or
DOS/32A stub binary and emits an MZ+LE executable that runs on
FreeDOS / DOSBox / QEMU+FreeDOS / dos_emu / real DOS without an
extra `dos4gw.exe`-style redistribution.

Used by sibling compilers `uc386` (C23) and `ucpp386` (C++) to
ship `.exe` artifacts without an Open Watcom dependency on the
build host. Pure Python, no external libs.

Public API:

    from upyle import parse_omf, link, write_le, STUB_DIR

    objects = [parse_omf(p) for p in obj_paths]
    image   = link(objects)
    stub    = (STUB_DIR / "pmodew_stub.bin").read_bytes()
    write_le(image, stub, "_pmodew_start", out_path)

For DOS/32A, transform the standalone DOS32A.EXE with
`bind_dos32a_stub(raw_bytes)` before passing to `write_le`.

Scope: 32-bit USE32 segments only (`_TEXT`/`_DATA`/`_BSS`); fixup
kinds rel32 and off32. No 16-bit, no far jumps, no COMDAT.
"""

from pathlib import Path as _Path

__version__ = "0.1.0"

# Directory where bundled extender stubs live as package data.
STUB_DIR = _Path(__file__).resolve().parent

from .pyle import (
    LinkedImage,
    OmfFixup,
    OmfObject,
    OmfPublic,
    OmfSegment,
    OutputSegment,
    bind_dos32a_stub,
    link,
    parse_omf,
    write_le,
)

__all__ = [
    "STUB_DIR",
    "LinkedImage",
    "OmfFixup",
    "OmfObject",
    "OmfPublic",
    "OmfSegment",
    "OutputSegment",
    "bind_dos32a_stub",
    "link",
    "parse_omf",
    "write_le",
    "__version__",
]
