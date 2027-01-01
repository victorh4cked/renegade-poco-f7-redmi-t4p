"""Offline-only loader-only HKUB fixture. Does not launch firmware or use USB."""
import hashlib
import os
from pathlib import Path
import struct
import subprocess
import shutil
import tempfile
import zlib

ROOT = Path(__file__).resolve().parent
import capstone as cs

PAGE = 4096
HEAD = struct.Struct("<4sIII")
ITEM = struct.Struct("<16sIIII")
NAME = b"loader".ljust(16, b"\0")


def need(condition, reason):
    if not condition:
        raise ValueError(reason)


def compile_probe():
    with tempfile.TemporaryDirectory(dir=ROOT) as folder:
        def run(*args):
            subprocess.run([shutil.which("zig") or "zig", *args], cwd=folder, check=True,
                           env=dict(os.environ, ZIG_GLOBAL_CACHE_DIR=str(Path(folder)/"cache")))
        run("cc", "-target", "aarch64-windows-gnu", "-c", ROOT/"Probe.S", "-o", "probe.obj")
        run("lld-link", "/machine:arm64", "/subsystem:efi_application", "/entry:EfiMain",
            "/nodefaultlib", "/timestamp:0", "/out:probe.efi", "probe.obj")
        return (Path(folder)/"probe.efi").read_bytes()


def pack(pe):
    head = HEAD.pack(b"HKUB", 1, 1, HEAD.size+ITEM.size)
    head += ITEM.pack(NAME, PAGE, len(pe), zlib.crc32(pe), 0)
    return head.ljust(PAGE, b"\0") + pe + bytes(-len(pe) % PAGE)


def unpack(blob):
    # Deliberately accept only the single-loader subset. No env or XNUP.
    need(len(blob) >= PAGE and len(blob) % PAGE == 0, "alignment")
    need(HEAD.unpack_from(blob) == (b"HKUB", 1, 1, 48), "header")
    name, offset, size, crc, reserved = ITEM.unpack_from(blob, 16)
    need(name == NAME and reserved == 0, "entry")
    need(offset == PAGE and 0 < size <= len(blob)-PAGE, "extent")
    end = offset + size
    need(len(blob) == end + (-end % PAGE), "trailing page")
    need(not any(blob[48:offset]) and not any(blob[end:]), "padding")
    pe = blob[offset:end]
    need(zlib.crc32(pe) == crc, "CRC32")
    return pe


def review(pe):
    need(pe[:2] == b"MZ" and len(pe) >= 512, "DOS")
    pos = struct.unpack_from("<I", pe, 60)[0]
    need(pe[pos:pos+8] == b"PE\0\0\x64\xaa\x01\0", "single ARM64 section")
    opt = pos + 24
    need(struct.unpack_from("<H", pe, opt)[0] == 0x20b, "PE32+")
    need(struct.unpack_from("<H", pe, opt+68)[0] == 10, "EFI application")
    need(not any(pe[opt+112:opt+240]), "unexpected PE directories")
    sec = opt+240
    length, rva, rawsize, start = struct.unpack_from("<4I", pe, sec+8)
    need(pe[sec:sec+8] == b".text\0\0\0" and length == 104, "text")
    need(struct.unpack_from("<I", pe, opt+16)[0] == rva, "entry")
    need(start+rawsize == len(pe) and length <= rawsize, "PE extent")
    code = pe[start:start+length]
    need(code[88:] == b"IBI SYSTBOOTSERV", "table signatures")
    md = cs.Cs(cs.CS_ARCH_ARM64, cs.CS_MODE_ARM)
    items = list(md.disasm(code[:84], 0))
    need(len(items) == 21 and all(i.mnemonic in {
        "cbz","ldr","adr","cmp","b.ne","b.lo","mov","movk","ret"
    } for i in items), "unexpected code")
    return [f"{i.address:02x} {i.mnemonic} {i.op_str}".rstrip() for i in items]


if __name__ == "__main__":
    pe = compile_probe()
    lines = review(pe)
    blob = pack(pe)
    need(unpack(blob) == pe, "round trip")
    print(*lines, sep="\n")
    for name, data in [("OnyxProbe.efi", pe), ("OnyxProbe.hkub", blob)]:
        print(name, len(data), hashlib.sha256(data).hexdigest())

