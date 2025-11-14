# Cyber Basics: Cryptography Toolkit

Welcome to **Cyber Basics**, a beginner-friendly cryptography toolkit for file hashing, integrity checking, encryption/decryption, and password management. This project is designed to help users understand and practice essential cybersecurity operations.

## Features

- **File Hashing:** Generate SHA hashes for files to detect tampering.
- **Integrity Verification:** Compare files to check for integrity.
- **AES Encryption/Decryption:** Secure messages using symmetric encryption.
- **RSA Encryption/Decryption:** Protect messages with asymmetric encryption.
- **Password Manager:** Assess password strength, hash passwords, and verify them securely.

## Getting Started

### Prerequisites

- Python 3.x
- Required modules (see below)

### Installation

1. Clone this repository:
    ```sh
    git clone <repo-url>
    cd cyber_basics
    ```

2. (Optional) Create and activate a virtual environment:
    ```sh
    python3 -m venv venv
    source venv/bin/activate
    ```

3. Install dependencies:
    ```sh
    pip install -r requirements.txt
    ```

### Usage

Run the toolkit from the command line:
```sh
python venv/main.py
```

Follow the interactive menu to select operations.

## Folder Structure

- `venv/main.py` — Main interactive script.
- `progs/hash.py` — File hashing and integrity functions.
- `progs/encryption.py` — AES and RSA encryption/decryption.
- `progs/password.py` — Password strength checking, hashing, and verification.

## Example Operations

- **Hash a file:** Enter the file path to get its SHA hash.
- **Check integrity:** Compare two files for tampering.
- **Encrypt/Decrypt:** Input a message to encrypt/decrypt with AES or RSA.
- **Password Manager:** Assess password strength, hash, and verify passwords.

## License

This project is for educational purposes.

---

Stay sharp and secure out there!
