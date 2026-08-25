from pwn import ELF, p32

elf = ELF("./spellbook", checksec=False)
funcs = ["ember_sigil", "glyph_conflux", "astral_spark", "binding_word"]
try:
    addrs = {name: elf.symbols[name] for name in funcs}
except KeyError as e:
    raise SystemExit(f"Symbol missing ({e}); binary is stripped, recover addresses in Ghidra/r2 manually.")

for name, addr in addrs.items():
    # p32() is little-endian 4-byte pack: 0x08048420 -> b'\x20\x84\x04\x08'
    print(f"{name}: {hex(addr)} -> {p32(addr).hex()}")
