def validate_plaintext(text):
    """Validate that plaintext contains only lowercase letters"""
    if not text:
        return False
    return all(c.islower() and c.isalpha() for c in text)

def validate_ciphertext(text):
    """Validate that ciphertext contains only uppercase letters"""
    if not text:
        return False
    return all(c.isupper() and c.isalpha() for c in text)

def encrypt(plaintext, key):
    """
    Encrypt plaintext using shift cipher
    Args:
        plaintext: lowercase string without numbers or special symbols
        key: shift value (0-25)
    Returns:
        ciphertext in uppercase
    """
    if not validate_plaintext(plaintext):
        raise ValueError("Plaintext must contain only lowercase letters")
    
    if not isinstance(key, int) or key < 0 or key > 25:
        raise ValueError("Key must be an integer between 0 and 25")
    
    ciphertext = ""
    for char in plaintext:
        # Shift the character
        shifted = (ord(char) - ord('a') + key) % 26
        # Convert to uppercase
        ciphertext += chr(shifted + ord('A'))
    
    return ciphertext

def decrypt(ciphertext, key):
    """
    Decrypt ciphertext using shift cipher
    Args:
        ciphertext: uppercase string without numbers or special symbols
        key: shift value (0-25)
    Returns:
        plaintext in lowercase
    """
    if not validate_ciphertext(ciphertext):
        raise ValueError("Ciphertext must contain only uppercase letters")
    
    if not isinstance(key, int) or key < 0 or key > 25:
        raise ValueError("Key must be an integer between 0 and 25")
    
    plaintext = ""
    for char in ciphertext:
        # Reverse shift the character
        shifted = (ord(char) - ord('A') - key) % 26
        # Convert to lowercase
        plaintext += chr(shifted + ord('a'))
    
    return plaintext

def brute_force(ciphertext):
    """
    Perform brute force attack on shift cipher
    Args:
        ciphertext: uppercase string without numbers or special symbols
    Returns:
        list of tuples (key, decrypted_text) for all possible keys
    """
    if not validate_ciphertext(ciphertext):
        raise ValueError("Ciphertext must contain only uppercase letters")
    
    results = []
    print("Brute Force Attack Results:")
    print("-" * 50)
    
    for key in range(26):
        decrypted = decrypt(ciphertext, key)
        results.append((key, decrypted))
        print(f"Key {key:2d}: {decrypted}")
    
    print("-" * 50)
    return results

# Main Program with User Input
if __name__ == "__main__":
    print("=" * 60)
    print("SHIFT CIPHER (CAESAR CIPHER) - LAB EXPERIMENT")
    print("=" * 60)
    
    while True:
        print("\nChoose an option:")
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Brute Force Attack")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '1':
            print("\n--- ENCRYPTION ---")
            plaintext = input("Enter plaintext (lowercase letters only): ").strip()
            try:
                key = int(input("Enter key (0-25): ").strip())
                ciphertext = encrypt(plaintext, key)
                print(f"\nPlaintext: {plaintext}")
                print(f"Key: {key}")
                print(f"Ciphertext: {ciphertext}")
            except ValueError as e:
                print(f"\nError: {e}")
        
        elif choice == '2':
            print("\n--- DECRYPTION ---")
            ciphertext = input("Enter ciphertext (uppercase letters only): ").strip()
            try:
                key = int(input("Enter key (0-25): ").strip())
                plaintext = decrypt(ciphertext, key)
                print(f"\nCiphertext: {ciphertext}")
                print(f"Key: {key}")
                print(f"Plaintext: {plaintext}")
            except ValueError as e:
                print(f"\nError: {e}")
        
        elif choice == '3':
            print("\n--- BRUTE FORCE ATTACK ---")
            ciphertext = input("Enter ciphertext to crack (uppercase letters only): ").strip()
            try:
                print()
                results = brute_force(ciphertext)
            except ValueError as e:
                print(f"\nError: {e}")
        
        elif choice == '4':
            print("\n" + "=" * 60)
            print("LAB EXPERIMENT COMPLETED SUCCESSFULLY")
            print("=" * 60)
            break
        
        else:
            print("\nInvalid choice! Please enter 1, 2, 3, or 4.")