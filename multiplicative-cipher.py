import math

def gcd(a, b):
    """Calculate Greatest Common Divisor"""
    while b:
        a, b = b, a % b
    return a

def is_coprime(a, b):
    """Check if two numbers are coprime (gcd = 1)"""
    return gcd(a, b) == 1

def get_valid_keys():
    """Get all valid keys that are coprime with 26"""
    valid_keys = []
    for k in range(1, 26):
        if is_coprime(k, 26):
            valid_keys.append(k)
    return valid_keys

def mod_inverse(a, m):
    """Find modular multiplicative inverse of a under modulo m"""
    for i in range(1, m):
        if (a * i) % m == 1:
            return i
    return None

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
    Encrypt plaintext using multiplicative cipher
    Args:
        plaintext: lowercase string without numbers or special symbols
        key: multiplicative key (must be coprime with 26)
    Returns:
        ciphertext in uppercase
    """
    if not validate_plaintext(plaintext):
        raise ValueError("Plaintext must contain only lowercase letters")
    
    if not isinstance(key, int) or key < 1 or key > 25:
        raise ValueError("Key must be an integer between 1 and 25")
    
    if not is_coprime(key, 26):
        raise ValueError(f"Key {key} is not coprime with 26. Valid keys: {get_valid_keys()}")
    
    ciphertext = ""
    for char in plaintext:
        # Get position (0-25)
        pos = ord(char) - ord('a')
        # Apply multiplicative cipher: C = (key * P) mod 26
        encrypted_pos = (key * pos) % 26
        # Convert to uppercase
        ciphertext += chr(encrypted_pos + ord('A'))
    
    return ciphertext

def decrypt(ciphertext, key):
    """
    Decrypt ciphertext using multiplicative cipher
    Args:
        ciphertext: uppercase string without numbers or special symbols
        key: multiplicative key (must be coprime with 26)
    Returns:
        plaintext in lowercase
    """
    if not validate_ciphertext(ciphertext):
        raise ValueError("Ciphertext must contain only uppercase letters")
    
    if not isinstance(key, int) or key < 1 or key > 25:
        raise ValueError("Key must be an integer between 1 and 25")
    
    if not is_coprime(key, 26):
        raise ValueError(f"Key {key} is not coprime with 26. Valid keys: {get_valid_keys()}")
    
    # Find modular inverse of key
    key_inverse = mod_inverse(key, 26)
    if key_inverse is None:
        raise ValueError(f"Cannot find modular inverse for key {key}")
    
    plaintext = ""
    for char in ciphertext:
        # Get position (0-25)
        pos = ord(char) - ord('A')
        # Apply decryption: P = (key_inverse * C) mod 26
        decrypted_pos = (key_inverse * pos) % 26
        # Convert to lowercase
        plaintext += chr(decrypted_pos + ord('a'))
    
    return plaintext

def brute_force(ciphertext):
    """
    Perform brute force attack on multiplicative cipher
    Args:
        ciphertext: uppercase string without numbers or special symbols
    Returns:
        list of tuples (key, decrypted_text) for all valid keys
    """
    if not validate_ciphertext(ciphertext):
        raise ValueError("Ciphertext must contain only uppercase letters")
    
    valid_keys = get_valid_keys()
    results = []
    
    print("Brute Force Attack Results:")
    print(f"Valid keys (coprime with 26): {valid_keys}")
    print("-" * 60)
    
    for key in valid_keys:
        try:
            decrypted = decrypt(ciphertext, key)
            results.append((key, decrypted))
            print(f"Key {key:2d}: {decrypted}")
        except Exception as e:
            print(f"Key {key:2d}: Error - {e}")
    
    print("-" * 60)
    return results

# Main Program with User Input
if __name__ == "__main__":
    print("=" * 60)
    print("MULTIPLICATIVE CIPHER - LAB EXPERIMENT")
    print("=" * 60)
    print(f"Valid keys (coprime with 26): {get_valid_keys()}")
    print("=" * 60)
    
    while True:
        print("\nChoose an option:")
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Brute Force Attack")
        print("4. Show valid keys")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '1':
            print("\n--- ENCRYPTION ---")
            plaintext = input("Enter plaintext (lowercase letters only): ").strip()
            try:
                key = int(input(f"Enter key (must be coprime with 26): ").strip())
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
                key = int(input(f"Enter key (must be coprime with 26): ").strip())
                plaintext = decrypt(ciphertext, key)
                print(f"\nCiphertext: {ciphertext}")
                print(f"Key: {key}")
                print(f"Key inverse (mod 26): {mod_inverse(key, 26)}")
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
            print("\n--- VALID KEYS ---")
            valid_keys = get_valid_keys()
            print(f"Keys coprime with 26: {valid_keys}")
            print(f"Total valid keys: {len(valid_keys)}")
            print("\nKey and their modular inverses:")
            for k in valid_keys:
                inv = mod_inverse(k, 26)
                print(f"Key {k:2d} -> Inverse: {inv:2d}")
        
        elif choice == '5':
            print("\n" + "=" * 60)
            print("LAB EXPERIMENT COMPLETED SUCCESSFULLY")
            print("=" * 60)
            break
        
        else:
            print("\nInvalid choice! Please enter 1, 2, 3, 4, or 5.")