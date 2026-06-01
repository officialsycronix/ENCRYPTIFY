import os
import logging
from cryptography.fernet import Fernet, InvalidToken
from key_manager import get_cipher

logger = logging.getLogger(__name__)


def encrypt_file(input_path: str, output_path: str) -> bool:
    if not os.path.exists(input_path):
        logger.error("Input file not found: %s", input_path)
        return False

    cipher = get_cipher()

    try:
        with open(input_path, "rb") as f:
            file_data = f.read()

        encrypted_data = cipher.encrypt(file_data)

        with open(output_path, "wb") as f:
            f.write(encrypted_data)

        logger.info("File encrypted: %s -> %s", input_path, output_path)
        return True

    except PermissionError:
        logger.error("Permission denied for %s", input_path)
        return False
    except Exception as e:
        logger.error("Encryption failed: %s", e)
        return False


def decrypt_file(input_path: str, output_path: str) -> bool:
    if not os.path.exists(input_path):
        logger.error("Encrypted file not found: %s", input_path)
        return False

    cipher = get_cipher()

    try:
        with open(input_path, "rb") as f:
            encrypted_data = f.read()

        decrypted_data = cipher.decrypt(encrypted_data)

        with open(output_path, "wb") as f:
            f.write(decrypted_data)

        logger.info("File decrypted: %s -> %s", input_path, output_path)
        return True

    except InvalidToken:
        logger.error("Wrong encryption key or corrupted file")
        return False
    except PermissionError:
        logger.error("Permission denied for %s", input_path)
        return False
    except Exception as e:
        logger.error("Decryption failed: %s", e)
        return False
