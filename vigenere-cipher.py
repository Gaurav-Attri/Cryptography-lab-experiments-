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

def validate_key(key):
    """Validate that key contains only lowercase letters"""
    if not key:
        return False
    return all(c.islower() and c.isalpha() for c in key)

def generate_key(plaintext, initial_key):
    """
    Generate extended key by repeating the initial key to match plaintext length
    Args:
        plaintext: the message to encrypt
        initial_key: the initial key
    Returns:
        extended key matching plaintext length
    """
    key = ""
    key_index = 0
    
    for char in plaintext:
        if char.isalpha():
            key += initial_key[key_index % len(initial_key)]
            key_index += 1
    
    return key

def encrypt(plaintext, initial_key):
    """
    Encrypt plaintext using Vigenère cipher
    Args:
        plaintext: lowercase string without numbers or special symbols
        initial_key: initial key that will be repeated
    Returns:
        ciphertext in uppercase
    """
    # Remove spaces from plaintext for validation
    plaintext_no_space = plaintext.replace(' ', '')
    
    if not validate_plaintext(plaintext_no_space):
        raise ValueError("Plaintext must contain only lowercase letters")
    
    if not validate_key(initial_key):
        raise ValueError("Key must contain only lowercase letters")
    
    # Generate the full key
    extended_key = generate_key(plaintext_no_space, initial_key)
    
    ciphertext = ""
    key_index = 0
    
    for char in plaintext:
        if char == ' ':
            ciphertext += ' '
        else:
            # Get positions
            plain_pos = ord(char) - ord('a')
            key_pos = ord(extended_key[key_index]) - ord('a')
            
            # Encrypt: C = (P + K) mod 26
            cipher_pos = (plain_pos + key_pos) % 26
            ciphertext += chr(cipher_pos + ord('A'))
            key_index += 1
    
    return ciphertext

def decrypt(ciphertext, initial_key):
    """
    Decrypt ciphertext using Vigenère cipher
    Args:
        ciphertext: uppercase string without numbers or special symbols
        initial_key: initial key that will be repeated
    Returns:
        plaintext in lowercase
    """
    # Remove spaces from ciphertext for validation
    ciphertext_no_space = ciphertext.replace(' ', '')
    
    if not validate_ciphertext(ciphertext_no_space):
        raise ValueError("Ciphertext must contain only uppercase letters")
    
    if not validate_key(initial_key):
        raise ValueError("Key must contain only lowercase letters")
    
    # Generate the full key
    extended_key = generate_key(ciphertext_no_space, initial_key)
    
    plaintext = ""
    key_index = 0
    
    for char in ciphertext:
        if char == ' ':
            plaintext += ' '
        else:
            # Get positions
            cipher_pos = ord(char) - ord('A')
            key_pos = ord(extended_key[key_index]) - ord('a')
            
            # Decrypt: P = (C - K) mod 26
            plain_pos = (cipher_pos - key_pos) % 26
            plaintext += chr(plain_pos + ord('a'))
            key_index += 1
    
    return plaintext

def calculate_fitness(text):
    """
    Calculate fitness score based on common English letter frequencies
    Higher score = more likely to be English text
    """
    # English letter frequency (approximate percentages)
    freq = {
        'e': 12.70, 't': 9.06, 'a': 8.17, 'o': 7.51, 'i': 6.97,
        'n': 6.75, 's': 6.33, 'h': 6.09, 'r': 5.99, 'd': 4.25,
        'l': 4.03, 'c': 2.78, 'u': 2.76, 'm': 2.41, 'w': 2.36,
        'f': 2.23, 'g': 2.02, 'y': 1.97, 'p': 1.93, 'b': 1.29,
        'v': 0.98, 'k': 0.77, 'j': 0.15, 'x': 0.15, 'q': 0.10, 'z': 0.07
    }
    
    score = 0
    text = text.lower().replace(' ', '')
    
    for char in text:
        if char in freq:
            score += freq[char]
    
    return score

def brute_force(ciphertext, max_key_length=10):
    """
    Perform brute force attack on Vigenère cipher
    Tries different key lengths and finds most likely keys
    Args:
        ciphertext: uppercase string
        max_key_length: maximum key length to try
    Returns:
        list of potential (key, decrypted_text, fitness_score) tuples
    """
    ciphertext_no_space = ciphertext.replace(' ', '')
    
    if not validate_ciphertext(ciphertext_no_space):
        raise ValueError("Ciphertext must contain only uppercase letters")
    
    print("Brute Force Attack - Trying different key lengths...")
    print("=" * 70)
    
    results = []
    
    # Try different key lengths
    for key_length in range(1, min(max_key_length + 1, len(ciphertext_no_space) + 1)):
        print(f"\nTrying key length: {key_length}")
        print("-" * 70)
        
        # For each key length, try to find the best key
        best_score = 0
        best_key = ""
        best_plaintext = ""
        
        # Simple approach: try common words as keys of this length
        common_keys = generate_common_keys(key_length)
        
        for test_key in common_keys:
            try:
                decrypted = decrypt(ciphertext, test_key)
                score = calculate_fitness(decrypted)
                
                if score > best_score:
                    best_score = score
                    best_key = test_key
                    best_plaintext = decrypted
            except:
                continue
        
        if best_key:
            results.append((best_key, best_plaintext, best_score))
            print(f"Best key: '{best_key}' -> '{best_plaintext}' (score: {best_score:.2f})")
    
    # Sort by fitness score
    results.sort(key=lambda x: x[2], reverse=True)
    
    print("\n" + "=" * 70)
    print("TOP 5 MOST LIKELY KEYS:")
    print("=" * 70)
    
    for i, (key, plaintext, score) in enumerate(results[:5], 1):
        print(f"{i}. Key: '{key}' (length {len(key)})")
        print(f"   Plaintext: '{plaintext}'")
        print(f"   Fitness Score: {score:.2f}")
        print()
    
    return results

def generate_common_keys(length):
    """Generate common keys of specified length for brute force"""
    # Common short words and patterns
    common = ['a', 'b', 'c', 'd', 'e', 'key', 'password', 'secret', 'code', 
              'word', 'love', 'hello', 'test', 'data', 'info', 'pass',
              'the', 'and', 'for', 'are', 'but', 'not', 'you', 'all']
    
    keys = []
    
    # Single character keys
    if length == 1:
        for i in range(26):
            keys.append(chr(ord('a') + i))
    
    # Multi-character keys
    else:
        for word in common:
            if len(word) == length:
                keys.append(word)
            elif len(word) < length:
                # Repeat the word
                repeated = (word * (length // len(word) + 1))[:length]
                keys.append(repeated)
        
        # Add letter patterns
        for char in 'abcdefghijklmnopqrstuvwxyz':
            keys.append(char * length)
    
    return keys[:100]  # Limit to 100 keys per length

# Main Program with User Input
if __name__ == "__main__":
    print("=" * 70)
    print("VIGENÈRE CIPHER - LAB EXPERIMENT")
    print("=" * 70)
    print("\nNote: Key is repeated automatically to match message length")
    print("=" * 70)
    
    while True:
        print("\nChoose an option:")
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Brute Force Attack")
        print("4. Example: Rustom to Kelvin")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '1':
            print("\n--- ENCRYPTION ---")
            plaintext = input("Enter plaintext (lowercase, spaces allowed): ").strip()
            initial_key = input("Enter initial key (lowercase): ").strip()
            
            try:
                plaintext_no_space = plaintext.replace(' ', '')
                extended_key = generate_key(plaintext_no_space, initial_key)
                
                print(f"\nPlaintext: {plaintext}")
                print(f"Initial Key: {initial_key}")
                print(f"Extended Key: {extended_key}")
                
                ciphertext = encrypt(plaintext, initial_key)
                print(f"Ciphertext: {ciphertext}")
                
            except ValueError as e:
                print(f"\nError: {e}")
        
        elif choice == '2':
            print("\n--- DECRYPTION ---")
            ciphertext = input("Enter ciphertext (uppercase, spaces allowed): ").strip()
            initial_key = input("Enter initial key (lowercase): ").strip()
            
            try:
                ciphertext_no_space = ciphertext.replace(' ', '')
                extended_key = generate_key(ciphertext_no_space, initial_key)
                
                print(f"\nCiphertext: {ciphertext}")
                print(f"Initial Key: {initial_key}")
                print(f"Extended Key: {extended_key}")
                
                plaintext = decrypt(ciphertext, initial_key)
                print(f"Plaintext: {plaintext}")
                
            except ValueError as e:
                print(f"\nError: {e}")
        
        elif choice == '3':
            print("\n--- BRUTE FORCE ATTACK ---")
            ciphertext = input("Enter ciphertext to crack (uppercase, spaces allowed): ").strip()
            max_length = input("Enter maximum key length to try (default 10): ").strip()
            
            if not max_length:
                max_length = 10
            else:
                max_length = int(max_length)
            
            print("\nNote: This may take some time depending on key length...")
            confirm = input("Continue? (yes/no): ").strip().lower()
            
            if confirm in ['yes', 'y']:
                try:
                    results = brute_force(ciphertext, max_length)
                except ValueError as e:
                    print(f"\nError: {e}")
            else:
                print("Brute force cancelled.")
        
        elif choice == '4':
            print("\n--- EXAMPLE: RUSTOM TO KELVIN ---")
            print("=" * 70)
            
            message = "meet me after toga party"
            key = "key"
            
            print(f"Rustom's Message: {message}")
            print(f"Initial Key: {key}")
            
            extended_key = generate_key(message.replace(' ', ''), key)
            print(f"Extended Key: {extended_key}")
            
            encrypted = encrypt(message, key)
            print(f"\nEncrypted Message: {encrypted}")
            
            decrypted = decrypt(encrypted, key)
            print(f"\nKelvin Decrypts: {decrypted}")
            
            print("\n" + "=" * 70)
        
        elif choice == '5':
            print("\n" + "=" * 70)
            print("LAB EXPERIMENT COMPLETED SUCCESSFULLY")
            print("=" * 70)
            break
        
        else:
            print("\nInvalid choice! Please enter 1, 2, 3, 4, or 5.")