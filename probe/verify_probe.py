"""Regression tests. Process only local files, never run the EFI application."""
from ram_probe import ROOT, compile_probe, pack, unpack, review, need, hashlib
import sys
import struct
import binascii

pe = compile_probe()
container = pack(pe)
need(hashlib.sha256(pe).hexdigest() ==
     "3afe6e916c5974842c9e0ebc1090a8abe86bf410ba170cba741d7095d120686a", "probe digest")
need(compile_probe() == pe and pack(pe) == container and unpack(container) == pe, "rebuild")
review(pe)
# Independent layout check against the fields in tools/mkubootimg.py.
need(container[:16] == b"HKUB"+struct.pack("<III",1,1,48), "version")
need(container[16:32] == b"loader"+bytes(10), "name")
need(struct.unpack_from("<4I",container,32) == (4096,1024,binascii.crc32(pe),0), "extent")
print("PASS: reproducible EFI and one-entry HKUB")
bad = [container[:-1], container[:4096], container+bytes(4096)]
for offset in (0,4,8,12,16,32,39,40,44,48,4096,8191):
    changed = bytearray(container)
    changed[offset] ^= 1
    bad.append(changed)
for i, blob in enumerate(bad):
    try:
        unpack(blob)
    except ValueError:
        continue
    raise ValueError(f"accepted malformed input {i}")
print("PASS: rejected",len(bad),"malformed containers")
