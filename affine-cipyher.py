import math

def gcd(a, b):
    """Calculate Greatest Common Divisor"""
    while b:
        a, b = b, a % b
    return a

def is_coprime(a, b):
    """Check if two numbers are coprime (gcd = 1)"""
    return gcd(a, b) == 1

def get_valid_key_a():
    """Get all valid values for key_a that are coprime with 26"""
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

def encrypt(plaintext, key_a, key_b):
    """
    Encrypt plaintext using affine cipher
    Args:
        plaintext: lowercase string without numbers or special symbols
        key_a: multiplicative key (must be coprime with 26)
        key_b: additive key (0-25)
    Returns:
        ciphertext in uppercase
    """
    if not validate_plaintext(plaintext):
        raise ValueError("Plaintext must contain only lowercase letters")
    
    if not isinstance(key_a, int) or key_a < 1 or key_a > 25:
        raise ValueError("Key A must be an integer between 1 and 25")
    
    if not is_coprime(key_a, 26):
        raise ValueError(f"Key A ({key_a}) is not coprime with 26. Valid keys: {get_valid_key_a()}")
    
    if not isinstance(key_b, int) or key_b < 0 or key_b > 25:
        raise ValueError("Key B must be an integer between 0 and 25")
    
    ciphertext = ""
    for char in plaintext:
        # Get position (0-25)
        pos = ord(char) - ord('a')
        # Apply affine cipher: C = (key_a * P + key_b) mod 26
        encrypted_pos = (key_a * pos + key_b) % 26
        # Convert to uppercase
        ciphertext += chr(encrypted_pos + ord('A'))
    
    return ciphertext

def decrypt(ciphertext, key_a, key_b):
    """
    Decrypt ciphertext using affine cipher
    Args:
        ciphertext: uppercase string without numbers or special symbols
        key_a: multiplicative key (must be coprime with 26)
        key_b: additive key (0-25)
    Returns:
        plaintext in lowercase
    """
    if not validate_ciphertext(ciphertext):
        raise ValueError("Ciphertext must contain only uppercase letters")
    
    if not isinstance(key_a, int) or key_a < 1 or key_a > 25:
        raise ValueError("Key A must be an integer between 1 and 25")
    
    if not is_coprime(key_a, 26):
        raise ValueError(f"Key A ({key_a}) is not coprime with 26. Valid keys: {get_valid_key_a()}")
    
    if not isinstance(key_b, int) or key_b < 0 or key_b > 25:
        raise ValueError("Key B must be an integer between 0 and 25")
    
    # Find modular inverse of key_a
    key_a_inverse = mod_inverse(key_a, 26)
    if key_a_inverse is None:
        raise ValueError(f"Cannot find modular inverse for key A ({key_a})")
    
    plaintext = ""
    for char in ciphertext:
        # Get position (0-25)
        pos = ord(char) - ord('A')
        # Apply decryption: P = key_a_inverse * (C - key_b) mod 26
        decrypted_pos = (key_a_inverse * (pos - key_b)) % 26
        # Convert to lowercase
        plaintext += chr(decrypted_pos + ord('a'))
    
    return plaintext

def brute_force(ciphertext):
    """
    Perform brute force attack on affine cipher
    Args:
        ciphertext: uppercase string without numbers or special symbols
    Returns:
        list of tuples (key_a, key_b, decrypted_text) for all valid key combinations
    """
    if not validate_ciphertext(ciphertext):
        raise ValueError("Ciphertext must contain only uppercase letters")
    
    valid_key_a = get_valid_key_a()
    results = []
    
    print("Brute Force Attack Results:")
    print(f"Valid Key A values (coprime with 26): {valid_key_a}")
    print(f"Valid Key B values: 0-25")
    print(f"Total combinations to try: {len(valid_key_a)} × 26 = {len(valid_key_a) * 26}")
    print("-" * 70)
    
    for key_a in valid_key_a:
        for key_b in range(26):
            try:
                decrypted = decrypt(ciphertext, key_a, key_b)
                results.append((key_a, key_b, decrypted))
                print(f"Key A={key_a:2d}, Key B={key_b:2d}: {decrypted}")
            except Exception as e:
                print(f"Key A={key_a:2d}, Key B={key_b:2d}: Error - {e}")
    
    print("-" * 70)
    print(f"Total decryptions attempted: {len(results)}")
    return results

# Main Program with User Input
if __name__ == "__main__":
    print("=" * 70)
    print("AFFINE CIPHER - LAB EXPERIMENT")
    print("=" * 70)
    print(f"Valid Key A values (coprime with 26): {get_valid_key_a()}")
    print(f"Valid Key B values: 0-25")
    print("=" * 70)
    
    while True:
        print("\nChoose an option:")
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Brute Force Attack")
        print("4. Show valid keys and inverses")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '1':
            print("\n--- ENCRYPTION ---")
            plaintext = input("Enter plaintext (lowercase letters only): ").strip()
            try:
                key_a = int(input(f"Enter Key A (must be coprime with 26): ").strip())
                key_b = int(input(f"Enter Key B (0-25): ").strip())
                ciphertext = encrypt(plaintext, key_a, key_b)
                print(f"\nPlaintext: {plaintext}")
                print(f"Key A: {key_a}")
                print(f"Key B: {key_b}")
                print(f"Ciphertext: {ciphertext}")
            except ValueError as e:
                print(f"\nError: {e}")
        
        elif choice == '2':
            print("\n--- DECRYPTION ---")
            ciphertext = input("Enter ciphertext (uppercase letters only): ").strip()
            try:
                key_a = int(input(f"Enter Key A (must be coprime with 26): ").strip())
                key_b = int(input(f"Enter Key B (0-25): ").strip())
                plaintext = decrypt(ciphertext, key_a, key_b)
                print(f"\nCiphertext: {ciphertext}")
                print(f"Key A: {key_a}")
                print(f"Key B: {key_b}")
                print(f"Key A inverse (mod 26): {mod_inverse(key_a, 26)}")
                print(f"Plaintext: {plaintext}")
            except ValueError as e:
                print(f"\nError: {e}")
        
        elif choice == '3':
            print("\n--- BRUTE FORCE ATTACK ---")
            ciphertext = input("Enter ciphertext to crack (uppercase letters only): ").strip()
            print("\nNote: This will try all possible key combinations.")
            confirm = input("Continue? (yes/no): ").strip().lower()
            if confirm in ['yes', 'y']:
                try:
                    print()
                    results = brute_force(ciphertext)
                except ValueError as e:
                    print(f"\nError: {e}")
            else:
                print("Brute force cancelled.")
        
        elif choice == '4':
            print("\n--- VALID KEYS AND INVERSES ---")
            valid_key_a = get_valid_key_a()
            print(f"\nKey A values coprime with 26: {valid_key_a}")
            print(f"Total valid Key A values: {len(valid_key_a)}")
            print(f"\nKey B values: 0-25 (26 possible values)")
            print(f"\nTotal key combinations: {len(valid_key_a)} × 26 = {len(valid_key_a) * 26}")
            print("\nKey A and their modular inverses:")
            print("-" * 40)
            for k in valid_key_a:
                inv = mod_inverse(k, 26)
                print(f"Key A = {k:2d} -> Inverse = {inv:2d}")
        
        elif choice == '5':
            print("\n" + "=" * 70)
            print("LAB EXPERIMENT COMPLETED SUCCESSFULLY")
            print("=" * 70)
            break
        
        else:
            print("\nInvalid choice! Please enter 1, 2, 3, 4, or 5.")