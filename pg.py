from cryptography.fernet import Fernet
import base64
import hashlib
import os

def generate_key(password):
    key = hashlib.sha256(password.encode()).digest()
    return base64.urlsafe_b64encode(key)

def encrypt_file(file_path, password):
    key = generate_key(password)
    fernet = Fernet(key)

    with open(file_path, "rb") as file:
        data = file.read()

    encrypted_data = fernet.encrypt(data)

    output_file = file_path + ".enc"

    with open(output_file, "wb") as file:
        file.write(encrypted_data)

    print(f"\n✅ File Encrypted Successfully!")
    print(f"Saved as: {output_file}")

def decrypt_file(file_path, password):
    key = generate_key(password)
    fernet = Fernet(key)

    try:
        with open(file_path, "rb") as file:
            encrypted_data = file.read()

        decrypted_data = fernet.decrypt(encrypted_data)

        output_file = file_path.replace(".enc", "_decrypted")

        with open(output_file, "wb") as file:
            file.write(decrypted_data)

        print(f"\n✅ File Decrypted Successfully!")
        print(f"Saved as: {output_file}")

    except Exception:
        print("\n❌ Wrong Password or Invalid Encrypted File!")

def main():
    while True:
        print("\n===== FILE ENCRYPTION TOOL =====")
        print("1. Encrypt File")
        print("2. Decrypt File")
        print("3. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            file_path = input("Enter File Path: ")

            if not os.path.exists(file_path):
                print("❌ File Not Found!")
                continue

            password = input("Enter Password: ")
            encrypt_file(file_path, password)

        elif choice == "2":
            file_path = input("Enter Encrypted File Path: ")

            if not os.path.exists(file_path):
                print("❌ File Not Found!")
                continue

            password = input("Enter Password: ")
            decrypt_file(file_path, password)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("❌ Invalid Choice!")

if __name__ == "__main__":
    main() 