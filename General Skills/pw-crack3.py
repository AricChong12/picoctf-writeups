enc = open("level3.flag.txt.enc", "rb").read()
known = b"picoCTF{"
key = bytes([a ^ b for a, b in zip(enc, known)])
print(key)

decrypted = bytes([c ^ key[i % len(key)] for i, c in enumerate(enc)])
print(decrypted.decode())