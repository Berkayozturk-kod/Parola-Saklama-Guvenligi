
import hashlib
import secrets


sifre = input("Şifrenizi girin: ")

# 1. Düz Hash (SHA-256)
duz_hash = hashlib.sha256(
    sifre.encode()
).hexdigest()

# 2. Tuzlu Hash (Salted SHA-256)
salt = secrets.token_bytes(16)

tuzlu_hash = hashlib.sha256(
    salt + sifre.encode()
).hexdigest()

# Sonuçları ekrana yazdır
print("\n DÜZ HASH SONUCU")
print(duz_hash)

print("\n TUZLU HASH SONUCU ")
print("Salt:", salt.hex())
print("Hash:", tuzlu_hash)

