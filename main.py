import os
import sys
import shutil
from pathlib import Path
import logging
from colorama import init, Fore, Style

from key_manager import get_cipher
from crypto_utils import encrypt_file, decrypt_file
from file_utils import get_file_info, secure_delete

init(autoreset=True)

__version__ = "1.0.0"
__author__ = "SYCRONIX"
__project__ = "ENCRYPTIFY"

BASE_DIR = Path(__file__).parent.resolve()
BANNER_PATH = BASE_DIR / "assets" / "banner.txt"
LOG_PATH = BASE_DIR / "encryptify.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
    handlers=[
        logging.FileHandler(LOG_PATH),
        logging.StreamHandler(sys.stdout),
    ],
)

logger = logging.getLogger(__name__)


def clear_screen() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def center_text(text: str, width: int | None = None) -> str:
    if width is None:
        width = shutil.get_terminal_size().columns
    lines = text.splitlines()
    centered = []
    for line in lines:
        stripped = line.rstrip()
        if stripped:
            pad = max(0, (width - len(stripped)) // 2)
            centered.append(" " * pad + stripped)
        else:
            centered.append("")
    return "\n".join(centered)


def print_banner() -> None:
    term_width = shutil.get_terminal_size().columns

    try:
        with open(BANNER_PATH, "r") as f:
            banner = f.read()
        print(Fore.CYAN + center_text(banner, term_width) + Style.RESET_ALL)
    except FileNotFoundError:
        print(Fore.RED + "[!] Banner file not found" + Style.RESET_ALL)

    line = "═" * 52
    print(Fore.GREEN + center_text(line, term_width) + Style.RESET_ALL)
    info = f"  Author : {__author__}  |  Version : {__version__}  |  Project : {__project__}  "
    print(Fore.YELLOW + center_text(info, term_width) + Style.RESET_ALL)
    print(Fore.GREEN + center_text(line, term_width) + Style.RESET_ALL)
    print()


def show_menu() -> None:
    print(Fore.CYAN + "\n  ╔══════════════════════════════════════╗")
    print("  ║      ENCRYPTIFY - MAIN MENU        ║")
    print("  ╠══════════════════════════════════════╣")
    print("  ║                                      ║")
    print("  ║  [1] Encrypt File                    ║")
    print("  ║  [2] Decrypt File                    ║")
    print("  ║  [3] Secure Delete File              ║")
    print("  ║  [4] File Information                ║")
    print("  ║  [5] Generate New Key                ║")
    print("  ║  [6] About                           ║")
    print("  ║  [0] Exit                            ║")
    print("  ║                                      ║")
    print("  ╚══════════════════════════════════════╝" + Style.RESET_ALL)


def _resolve_output(input_path: str, output_path: str) -> str:
    if not os.path.isabs(output_path):
        input_dir = os.path.dirname(os.path.abspath(input_path))
        output_path = os.path.join(input_dir, output_path)
    return output_path


def handle_encrypt() -> None:
    print(Fore.BLUE + "\n  ── Encrypt File ──" + Style.RESET_ALL)
    input_file = input(Fore.WHITE + "  [>] File to encrypt: " + Style.RESET_ALL).strip()
    output_file = input(Fore.WHITE + "  [>] Output encrypted file: " + Style.RESET_ALL).strip()

    if not input_file or not output_file:
        print(Fore.RED + "  [!] Both filenames are required" + Style.RESET_ALL)
        return

    output_file = _resolve_output(input_file, output_file)

    print(Fore.YELLOW + "  [+] Encrypting..." + Style.RESET_ALL)
    if encrypt_file(input_file, output_file):
        print(Fore.GREEN + f"  [+] Successfully encrypted → {output_file}" + Style.RESET_ALL)
    else:
        print(Fore.RED + "  [!] Encryption failed. Check logs." + Style.RESET_ALL)


def handle_decrypt() -> None:
    print(Fore.BLUE + "\n  ── Decrypt File ──" + Style.RESET_ALL)
    input_file = input(Fore.WHITE + "  [>] Encrypted file: " + Style.RESET_ALL).strip()
    output_file = input(Fore.WHITE + "  [>] Output decrypted file: " + Style.RESET_ALL).strip()

    if not input_file or not output_file:
        print(Fore.RED + "  [!] Both filenames are required" + Style.RESET_ALL)
        return

    output_file = _resolve_output(input_file, output_file)

    print(Fore.YELLOW + "  [+] Decrypting..." + Style.RESET_ALL)
    if decrypt_file(input_file, output_file):
        print(Fore.GREEN + f"  [+] Successfully decrypted → {output_file}" + Style.RESET_ALL)
    else:
        print(Fore.RED + "  [!] Decryption failed. Wrong key or corrupted file?" + Style.RESET_ALL)


def handle_secure_delete() -> None:
    print(Fore.BLUE + "\n  ── Secure Delete File ──" + Style.RESET_ALL)
    target = input(Fore.WHITE + "  [>] File to securely delete: " + Style.RESET_ALL).strip()

    if not target:
        print(Fore.RED + "  [!] Filename is required" + Style.RESET_ALL)
        return

    confirm = input(Fore.RED + f"  [!] Are you sure you want to permanently delete '{target}'? (y/N): " + Style.RESET_ALL).strip().lower()
    if confirm != "y":
        print(Fore.YELLOW + "  [-] Operation cancelled" + Style.RESET_ALL)
        return

    print(Fore.YELLOW + "  [+] Overwriting and deleting..." + Style.RESET_ALL)
    if secure_delete(target):
        print(Fore.GREEN + "  [+] File securely deleted" + Style.RESET_ALL)
    else:
        print(Fore.RED + "  [!] Secure delete failed" + Style.RESET_ALL)


def handle_file_info() -> None:
    print(Fore.BLUE + "\n  ── File Information ──" + Style.RESET_ALL)
    target = input(Fore.WHITE + "  [>] File to inspect: " + Style.RESET_ALL).strip()

    if not target:
        print(Fore.RED + "  [!] Filename is required" + Style.RESET_ALL)
        return

    info = get_file_info(target)
    if not info["exists"]:
        print(Fore.RED + "  [!] File not found" + Style.RESET_ALL)
        return

    print(Fore.CYAN + "\n  ═══════════════════════════════" + Style.RESET_ALL)
    print(Fore.WHITE + f"  Name        : {info['name']}")
    print(Fore.WHITE + f"  Extension   : {info['extension']}")
    print(Fore.WHITE + f"  Size        : {info['size_readable']} ({info['size']} bytes)")
    print(Fore.WHITE + f"  Modified    : {info['last_modified']}")
    print(Fore.CYAN + "  ═══════════════════════════════" + Style.RESET_ALL)


def handle_generate_key() -> None:
    print(Fore.BLUE + "\n  ── Generate New Key ──" + Style.RESET_ALL)
    print(Fore.RED + "  [!] WARNING: Generating a new key will make files encrypted")
    print("       with the old key permanently unrecoverable." + Style.RESET_ALL)

    confirm = input(Fore.RED + "  [!] Are you sure? (y/N): " + Style.RESET_ALL).strip().lower()
    if confirm != "y":
        print(Fore.YELLOW + "  [-] Operation cancelled" + Style.RESET_ALL)
        return

    from key_manager import generate_key, save_key
    key = generate_key()
    save_key(key)
    print(Fore.GREEN + "  [+] New encryption key generated and saved" + Style.RESET_ALL)


def handle_about() -> None:
    print(Fore.CYAN + "\n  ══════════════════════════════════════")
    print("        ENCRYPTIFY - About")
    print("  ══════════════════════════════════════")
    print(Fore.WHITE + f"  Project  : {__project__}")
    print(Fore.WHITE + f"  Version  : {__version__}")
    print(Fore.WHITE + f"  Author   : {__author__}")
    print(Fore.WHITE + "  License  : MIT")
    print(Fore.WHITE + "  Cipher   : AES-128 (Fernet)")
    print(Fore.WHITE + "  Language : Python 3")
    print(Fore.CYAN + "  ══════════════════════════════════════")
    print(Fore.MAGENTA + "  Encryptify - Secure Your Files.")
    print("  Built with ❤️  by SYCRONIX")
    print(Fore.CYAN + "  ══════════════════════════════════════" + Style.RESET_ALL)
    input(Fore.WHITE + "\n  Press Enter to continue..." + Style.RESET_ALL)


def main() -> None:
    try:
        get_cipher()
    except Exception as e:
        logger.critical("Failed to initialize encryption: %s", e)
        print(Fore.RED + f"[!] Fatal: {e}" + Style.RESET_ALL)
        sys.exit(1)

    while True:
        clear_screen()
        print_banner()
        show_menu()

        choice = input(Fore.GREEN + "\n  [>] Select option: " + Style.RESET_ALL).strip()

        if choice == "1":
            handle_encrypt()
        elif choice == "2":
            handle_decrypt()
        elif choice == "3":
            handle_secure_delete()
        elif choice == "4":
            handle_file_info()
        elif choice == "5":
            handle_generate_key()
        elif choice == "6":
            handle_about()
        elif choice == "0":
            print(Fore.YELLOW + "\n  [-] Exiting ENCRYPTIFY. Stay secure." + Style.RESET_ALL)
            sys.exit(0)
        else:
            print(Fore.RED + "  [!] Invalid option" + Style.RESET_ALL)

        input(Fore.WHITE + "\n  Press Enter to continue..." + Style.RESET_ALL)


if __name__ == "__main__":
    main()
