from cryptography.fernet import Fernet

key = Fernet.generate_key()
cipher = Fernet(key)

password = input("Enter a password: ")

encrypted = cipher.encrypt(password.encode())

print("\nEncrypted Password:")
print(encrypted)

decrypted = cipher.decrypt(encrypted).decode()

print("\nDecrypted Password:")
print(decrypted)
