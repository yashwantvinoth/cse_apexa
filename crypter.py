from cryptography.fernet import Fernet

def generate_key():
    return Fernet.generate_key()

def encrypt_config(config_data, key):
    cipher_suite = Fernet(key)
    encrypted_data = cipher_suite.encrypt(config_data.encode())
    return encrypted_data

def decrypt_config(encrypted_data, key):
    cipher_suite = Fernet(key)
    decrypted_data = cipher_suite.decrypt(encrypted_data)
    return decrypted_data.decode()

def main():
    # Generate or load encryption key
    key = generate_key()  # You may want to store and load this key securely
    
    # Sample configuration data
    config_data = "DublinDublin@01"
    
    # Encrypt configuration
    encrypted_data = encrypt_config(config_data, key)
    print("Encrypted configuration:", encrypted_data)
    
    # Decrypt configuration
    decrypted_data = decrypt_config(encrypted_data, key)
    print("Decrypted configuration:", decrypted_data)
    print("Key:", key)

if __name__ == "__main__":
    main()

