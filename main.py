from cryptography.fernet import Fernet
import os

def generate_key():
    """Generate a new encryption key and save it to a file."""
    key = Fernet.generate_key()
    with open('encryption_key.key', 'wb') as key_file:
        key_file.write(key)
    return key

def load_key():
    """Load the encryption key from a file."""
    try:
        with open('encryption_key.key', 'rb') as key_file:
            return key_file.read()
    except FileNotFoundError:
        print("Key file not found. Generating a new key...")
        return generate_key()

def encrypt_file(input_file, output_file):
    """Encrypt the input file and save it to output file."""
    try:
        # Load or generate the key
        key = load_key()
        fernet = Fernet(key)
        
        # Read the input file
        with open(input_file, 'rb') as file:
            file_data = file.read()
        
        # Encrypt the data
        encrypted_data = fernet.encrypt(file_data)
        
        # Write the encrypted data to output file
        with open(output_file, 'wb') as file:
            file.write(encrypted_data)
        
        print(f"File encrypted successfully. Saved as {output_file}")
        
    except Exception as e:
        print(f"Error during encryption: {str(e)}")

def decrypt_file(input_file, output_file):
    """Decrypt the input file and save it to output file."""
    try:
        # Load the key
        key = load_key()
        fernet = Fernet(key)
        
        # Read the encrypted file
        with open(input_file, 'rb') as file:
            encrypted_data = file.read()
        
        # Decrypt the data
        decrypted_data = fernet.decrypt(encrypted_data)
        
        # Write the decrypted data to output file
        with open(output_file, 'wb') as file:
            file.write(decrypted_data)
        
        print(f"File decrypted successfully. Saved as {output_file}")
        
    except Exception as e:
        print(f"Error during decryption: {str(e)}")

def main():
    while True:
        print("\nFile Encryption/Decryption Program")
        print("1. Encrypt a file")
        print("2. Decrypt a file")
        print("3. Exit")
        
        choice = input("Enter your choice (1-3): ")
        
        if choice == '1':
            input_file = input("Enter the input file path: ")
            output_file = input("Enter the output file path for encrypted file: ")
            if os.path.exists(input_file):
                encrypt_file(input_file, output_file)
            else:
                print("Input file does not exist!")
                
        elif choice == '2':
            input_file = input("Enter the encrypted file path: ")
            output_file = input("Enter the output file path for decrypted file: ")
            if os.path.exists(input_file):
                decrypt_file(input_file, output_file)
            else:
                print("Input file does not exist!")
                
        elif choice == '3':
            print("Exiting program...")
            break
            
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()