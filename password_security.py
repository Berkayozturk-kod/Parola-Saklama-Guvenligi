
import hashlib
import secrets
import hmac

def store_password(password):
    # Rastgele salt üret
    salt = secrets.token_bytes(16)

    # Paroladan güvenli hash üret
    hashed = hashlib.scrypt(
        password.encode(),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
        dklen=32
    )

    # Salt ve hash saklanır
    return salt.hex(), hashed.hex()


def verify_password(password, salt_hex, hash_hex):
    salt = bytes.fromhex(salt_hex)

    new_hash = hashlib.scrypt(
        password.encode(),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
        dklen=32
    )

    return hmac.compare_digest(
        new_hash.hex(),
        hash_hex
    )


# Örnek kullanım
salt, stored_hash = store_password("OrnekParola123!")

print("Doğru parola:",
      verify_password("OrnekParola123!",
                      salt, stored_hash))

print("Yanlış parola:",
      verify_password("YanlisParola",
                      salt, stored_hash))
