import os
from pathlib import Path
import logging
from cryptography.fernet import Fernet

logger = logging.getLogger(__name__)

KEY_DIR = Path(__file__).parent.resolve()
KEY_FILE = str(KEY_DIR / "key.key")


def generate_key() -> bytes:
    key = Fernet.generate_key()
    logger.info("New encryption key generated")
    return key


def save_key(key: bytes, path: str = KEY_FILE) -> None:
    with open(path, "wb") as f:
        f.write(key)
    logger.info("Key saved to %s", path)


def load_key(path: str = KEY_FILE) -> bytes:
    if not os.path.exists(path):
        logger.warning("Key file not found at %s. Generating new key...", path)
        key = generate_key()
        save_key(key, path)
        return key
    with open(path, "rb") as f:
        key = f.read()
    logger.info("Key loaded from %s", path)
    return key


def get_cipher(path: str = KEY_FILE) -> Fernet:
    key = load_key(path)
    return Fernet(key)
