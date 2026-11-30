import base64
import os
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def derive_key(password: str, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))

def protect_image(image_bytes, password):
    salt = os.urandom(16)
    key = derive_key(password, salt)
    f = Fernet(key)
    encrypted_data = f.encrypt(image_bytes)
    return salt + encrypted_data  # Salt is saved at the start of the file

def recover_image(combined_data, password):
    salt = combined_data[:16]
    encrypted_content = combined_data[16:]
    key = derive_key(password, salt)
    f = Fernet(key)
    return f.decrypt(encrypted_content)