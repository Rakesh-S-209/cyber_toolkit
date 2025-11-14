from progs.hash import hash_file, verify_integrity
from progs.encryption import aes_ed, rsa_ed
from progs.password import check_strength, hash_pw, verify_password
from getpass import getpass

def menu():
    print("\nSelect operation:")
    print("1. Hash file")
    print("2. Check file integrity")
    print("3. AES Encrypt/Decrypt")
    print("4. RSA Encrypt/Decrypt")
    print("5. Password Manager")
    print("0. Exit")

print(
    """
    Inititaing Cryptography Toolkit v0.0.1..
    \nWelcome, Agent! Your mssion, should you to choose to accept it:
    - Analyse and hash files to detect tampering
    - Encrypt and Decrypt messages with AES and RSA
    - Securely manage passwords and assess their strength

    All Systems online. Data protection protocols active.
    Prepare to enter the world of digital secrecy!!
    """
)

while True:
    menu()
    choice = input("Enter your chocie: ")
    if choice == "0":
        break
    elif choice == "1":
        file_path = input("Enter file path: ")
        print("SHA of File is:", hash_file(file_path))
    elif choice == "2":
        file_path1 = input("Enter file path 1: ")
        file_path2 = input("Enter file path 2: ")
        print(verify_integrity(file_path1, file_path2))
    elif choice == "3":
        message = input("Enter message: ")
        key, ciphertext, plaintext = aes_ed(message)
        print("AES key:", key)
        print("AES Ciphertext:", ciphertext)
        print("AES Plaintext:", plaintext)
    elif choice == "4":
        message = input("Enter message:")
        ciphertext, plaintext = rsa_ed(message)
        print("RSA message, encrypted with a public key:", ciphertext)
        print("RSA message, decrypted with a private key:", plaintext)
    elif choice == "5":
        while True:
            passw = getpass("Enter the password: ")
            print(check_strength(passw))
            if check_strength(passw).startswith("Weak"):
                print("Choose a different password")
            else:
                break
        hashed_password = hash_pw(passw)
        print("Hashed password:", hashed_password)
        attempt = getpass("Re-enter the password to verify: ")
        print(verify_password(attempt, hashed_password))
    else:
        print("Invalid choice")

print("Agent, you are exiting your cryptography toolkit. Stay sharp and secure out there!")