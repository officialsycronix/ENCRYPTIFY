# ENCRYPTIFY

> A professional terminal-based file encryption/decryption tool with a cyberpunk hacker-style CLI interface.

```
███████╗███╗   ██╗ ██████╗██████╗ ██╗   ██╗██████╗ ████████╗██╗███████╗██╗   ██╗
██╔════╝████╗  ██║██╔════╝██╔══██╗╚██╗ ██╔╝██╔══██╗╚══██╔══╝██║██╔════╝╚██╗ ██╔╝
█████╗  ██╔██╗ ██║██║     ██████╔╝ ╚████╔╝ ██████╔╝   ██║   ██║█████╗   ╚████╔╝
██╔══╝  ██║╚██╗██║██║     ██╔══██╗  ╚██╔╝  ██╔═══╝    ██║   ██║██╔══╝    ╚██╔╝
███████╗██║ ╚████║╚██████╗██║  ██║   ██║   ██║        ██║   ██║██║        ██║
╚══════╝╚═╝  ╚═══╝ ╚═════╝╚═╝  ╚═╝   ╚═╝   ╚═╝        ╚═╝   ╚═╝╚═╝        ╚═╝
```

## Features

- **File Encryption** - Encrypt any file using AES-128 via Fernet (cryptography library)
- **File Decryption** - Decrypt previously encrypted files
- **Secure Delete** - Overwrite file contents 3 passes before deletion
- **File Information** - View file name, extension, size, and last modified time
- **Automatic Key Management** - Auto-generates and loads `key.key` on startup
- **Colored Terminal UI** - Cyberpunk-themed hacker interface with colorama
- **Logging System** - All operations logged to `encryptify.log`
- **Error Handling** - Graceful handling of missing files, wrong keys, permission errors

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

```bash

# Clone or download the project
git clone https://github.com/officialsycronix/ENCRYPTIFY.git

# Move into Encryptify directory
cd ENCRYPTIFY

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

## Usage

1. **Encrypt File** - Select option `[1]`, enter filename and output name
2. **Decrypt File** - Select option `[2]`, enter encrypted file and output name
3. **Secure Delete** - Select option `[3]`, confirm to permanently delete
4. **File Information** - Select option `[4]`, view file details
5. **Generate New Key** - Select option `[5]`, replaces `key.key`
6. **About** - Select option `[6]`, view version and credits

### Example

```
[>] File to encrypt: hello.txt
[>] Output encrypted file: secret.enc
[+] Successfully encrypted -> secret.enc
```

## Screenshots

> *Screenshots will be added in a future release.*

| Feature | Description |
|---------|-------------|
| Main Menu | Cyberpunk-styled menu with 6 options |
| Encryption | File encrypted with Fernet (AES-128) |
| Decryption | File decrypted with matching key |
| Secure Delete | 3-pass overwrite + permanent deletion |

## Project Structure

```
Encryptify/
├── main.py            # Entry point, menu, UI
├── crypto_utils.py    # Encrypt/decrypt logic
├── key_manager.py     # Key generation & loading
├── file_utils.py      # File info & secure delete
├── assets/
│   └── banner.txt     # ASCII art banner
├── requirements.txt   # Python dependencies
└── README.md          # Documentation
```

## Author

**SYCRONIX**

- **Project:** ENCRYPTIFY
- **Version:** 1.0.0
- **License:** MIT
- **Cipher:** AES-128 (Fernet)

Built with ❤️ for the cyberpunk community.

## Roadmap

- [x] File encryption/decryption
- [x] Secure file deletion
- [x] File information viewer
- [x] Automatic key management
- [ ] Folder encryption
- [ ] Password-based encryption
- [ ] GUI version (PyQt/Tkinter)
- [ ] Multi-file batch encryption
- [ ] Hash verification (SHA-256)
- [ ] Backup system
- [ ] Drag & drop support
