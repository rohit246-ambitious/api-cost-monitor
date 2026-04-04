from cryptography.fernet import Fernet
import base64
from django.conf import settings


def get_cipher():
    key = settings.SECRET_KEY[:32].encode()
    key = base64.urlsafe_b64encode(key)
    return Fernet(key)


def encrypt_text(text: str) -> str:
    cipher = get_cipher()
    return cipher.encrypt(text.encode()).decode()


def decrypt_text(token: str) -> str:
    cipher = get_cipher()
    return cipher.decrypt(token.encode()).decode()