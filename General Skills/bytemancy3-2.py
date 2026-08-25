from pwn import *

HOST, PORT = "green-hill.picoctf.net", 62553

elf = ELF("./spellbook", checksec=False)
funcs = ["ember_sigil", "glyph_conflux", "astral_spark", "binding_word"]
addrs = {name: elf.symbols[name] for name in funcs}

r = remote(HOST, PORT)
r.recvuntil(b"unlock the flag.")  # banner

for _ in range(3):
    line = r.recvuntil(b"==> ", timeout=5).decode()
    print("DEBUG round prompt:", repr(line))   # confirm quote style on first run
    # The parsing is brittle: if app.py prints "ember_sigil" without quotes,
    # adjust the substring test (e.g., drop the quotes).
    for name in funcs:
        if f"'{name}'" in line:
            r.send(p32(addrs[name]))   # send, NOT sendline - exact 4 bytes
            break

print(r.recvall(timeout=3).decode())
