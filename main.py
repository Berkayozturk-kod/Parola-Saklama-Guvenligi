
import hashlib
import secrets

# Sentetik örnek parolalar
passwords = [
    "OrnekParola123!",
    "OrnekParola123!",
    "DenemeParola456!"
]

# Düz hash (SHA-256)
def plain_hash(password):
    return hashlib.sha256(
        password.encode()
    ).hexdigest()


# Tuzlu hash (SHA-256)
def salted_hash(password):
    salt = secrets.token_bytes(16)

    hashed = hashlib.sha256(
        salt + password.encode()
    ).hexdigest()

    return salt.hex(), hashed


print("DÜZ HASH SONUÇLARI")

for password in passwords:
    print(plain_hash(password))


print("\nTUZLU HASH SONUÇLARI")

for password in passwords:
    salt, hashed = salted_hash(password)

    print("Salt:", salt)
    print("Hash:", hashed)
