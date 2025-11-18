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

def create_playfair_matrix(keyword):
    """
    Create a 5x5 Playfair matrix from a keyword
    Args:
        keyword: string to generate matrix (duplicates removed, I/J combined)
    Returns:
        5x5 matrix as list of lists
    """
    # Convert keyword to lowercase and remove duplicates while preserving order
    keyword = keyword.lower().replace('j', 'i')
    seen = set()
    key_letters = []
    for char in keyword:
        if char.isalpha() and char not in seen:
            seen.add(char)
            key_letters.append(char)
    
    # Add remaining letters of alphabet (a-z except j)
    alphabet = 'abcdefghiklmnopqrstuvwxyz'  # 'j' is excluded
    for char in alphabet:
        if char not in seen:
            key_letters.append(char)
    
    # Create 5x5 matrix
    matrix = []
    for i in range(5):
        row = key_letters[i*5:(i+1)*5]
        matrix.append(row)
    
    return matrix

def display_matrix(matrix):
    """Display the Playfair matrix in a formatted way"""
    print("\nPlayfair Matrix:")
    print("-" * 25)
    for row in matrix:
        print("  ".join(row).upper())
    print("-" * 25)

def find_position(matrix, char):
    """Find the row and column position of a character in the matrix"""
    char = char.lower().replace('j', 'i')
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == char:
                return i, j
    return None, None

def prepare_text(text):
    """
    Prepare text for Playfair cipher by:
    1. Converting to lowercase
    2. Replacing J with I
    3. Breaking into digraphs (pairs)
    4. Adding 'x' between duplicate letters in a pair
    5. Adding 'x' at the end if odd length
    """
    text = text.lower().replace('j', 'i').replace(' ', '')
    prepared = []
    
    i = 0
    while i < len(text):
        a = text[i]
        
        if i + 1 < len(text):
            b = text[i + 1]
            # If both letters are the same, insert 'x'
            if a == b:
                prepared.append(a + 'x')
                i += 1
            else:
                prepared.append(a + b)
                i += 2
        else:
            # Odd length, add 'x' at the end
            prepared.append(a + 'x')
            i += 1
    
    return prepared

def encrypt(plaintext, keyword):
    """
    Encrypt plaintext using Playfair cipher
    Args:
        plaintext: lowercase string
        keyword: keyword to generate matrix
    Returns:
        ciphertext in uppercase
    """
    if not validate_plaintext(plaintext.replace(' ', '')):
        raise ValueError("Plaintext must contain only lowercase letters")
    
    matrix = create_playfair_matrix(keyword)
    digraphs = prepare_text(plaintext)
    ciphertext = ""
    
    for digraph in digraphs:
        a, b = digraph[0], digraph[1]
        row_a, col_a = find_position(matrix, a)
        row_b, col_b = find_position(matrix, b)
        
        # Rule 1: Same row - shift right
        if row_a == row_b:
            cipher_a = matrix[row_a][(col_a + 1) % 5]
            cipher_b = matrix[row_b][(col_b + 1) % 5]
        
        # Rule 2: Same column - shift down
        elif col_a == col_b:
            cipher_a = matrix[(row_a + 1) % 5][col_a]
            cipher_b = matrix[(row_b + 1) % 5][col_b]
        
        # Rule 3: Rectangle - swap columns
        else:
            cipher_a = matrix[row_a][col_b]
            cipher_b = matrix[row_b][col_a]
        
        ciphertext += cipher_a.upper() + cipher_b.upper()
    
    return ciphertext

def decrypt(ciphertext, keyword):
    """
    Decrypt ciphertext using Playfair cipher
    Args:
        ciphertext: uppercase string
        keyword: keyword to generate matrix
    Returns:
        plaintext in lowercase
    """
    if not validate_ciphertext(ciphertext.replace(' ', '')):
        raise ValueError("Ciphertext must contain only uppercase letters")
    
    matrix = create_playfair_matrix(keyword)
    ciphertext = ciphertext.lower().replace(' ', '')
    
    # Break into digraphs
    digraphs = [ciphertext[i:i+2] for i in range(0, len(ciphertext), 2)]
    plaintext = ""
    
    for digraph in digraphs:
        if len(digraph) < 2:
            break
            
        a, b = digraph[0], digraph[1]
        row_a, col_a = find_position(matrix, a)
        row_b, col_b = find_position(matrix, b)
        
        # Rule 1: Same row - shift left
        if row_a == row_b:
            plain_a = matrix[row_a][(col_a - 1) % 5]
            plain_b = matrix[row_b][(col_b - 1) % 5]
        
        # Rule 2: Same column - shift up
        elif col_a == col_b:
            plain_a = matrix[(row_a - 1) % 5][col_a]
            plain_b = matrix[(row_b - 1) % 5][col_b]
        
        # Rule 3: Rectangle - swap columns
        else:
            plain_a = matrix[row_a][col_b]
            plain_b = matrix[row_b][col_a]
        
        plaintext += plain_a + plain_b
    
    return plaintext

# Main Program with User Input
if __name__ == "__main__":
    print("=" * 70)
    print("PLAYFAIR CIPHER - LAB EXPERIMENT")
    print("=" * 70)
    print("\nNote: J and I are treated as the same letter in Playfair cipher")
    print("=" * 70)
    
    while True:
        print("\nChoose an option:")
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Display matrix for a keyword")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '1':
            print("\n--- ENCRYPTION ---")
            plaintext = input("Enter plaintext (lowercase letters only): ").strip()
            keyword = input("Enter keyword (no repeated letters): ").strip()
            
            try:
                matrix = create_playfair_matrix(keyword)
                display_matrix(matrix)
                
                digraphs = prepare_text(plaintext)
                print(f"\nOriginal text: {plaintext}")
                print(f"Prepared digraphs: {' '.join(digraphs)}")
                
                ciphertext = encrypt(plaintext, keyword)
                print(f"\nKeyword: {keyword}")
                print(f"Plaintext: {plaintext}")
                print(f"Ciphertext: {ciphertext}")
                
            except ValueError as e:
                print(f"\nError: {e}")
        
        elif choice == '2':
            print("\n--- DECRYPTION ---")
            ciphertext = input("Enter ciphertext (uppercase letters only): ").strip()
            keyword = input("Enter keyword (no repeated letters): ").strip()
            
            try:
                matrix = create_playfair_matrix(keyword)
                display_matrix(matrix)
                
                plaintext = decrypt(ciphertext, keyword)
                print(f"\nKeyword: {keyword}")
                print(f"Ciphertext: {ciphertext}")
                print(f"Plaintext: {plaintext}")
                print(f"\nNote: Remove padding 'x' characters if present")
                
            except ValueError as e:
                print(f"\nError: {e}")
        
        elif choice == '3':
            print("\n--- DISPLAY MATRIX ---")
            keyword = input("Enter keyword (no repeated letters): ").strip()
            
            try:
                matrix = create_playfair_matrix(keyword)
                display_matrix(matrix)
                print(f"\nKeyword used: {keyword}")
                
                # Show the complete string
                matrix_str = ""
                for row in matrix:
                    matrix_str += "".join(row)
                print(f"Matrix sequence: {matrix_str.upper()}")
                
            except Exception as e:
                print(f"\nError: {e}")
        
        elif choice == '4':
            print("\n" + "=" * 70)
            print("LAB EXPERIMENT COMPLETED SUCCESSFULLY")
            print("=" * 70)
            break
        
        else:
            print("\nInvalid choice! Please enter 1, 2, 3, or 4.")
    
    # Example demonstration
    print("\n" + "=" * 70)
    print("EXAMPLE DEMONSTRATION")
    print("=" * 70)
    print("\nExample 1:")
    print("Keyword: 'keyword'")
    matrix = create_playfair_matrix('keyword')
    display_matrix(matrix)
    
    test_plain = "hello world"
    print(f"\nPlaintext: {test_plain}")
    test_cipher = encrypt(test_plain, 'keyword')
    print(f"Ciphertext: {test_cipher}")
    test_decrypt = decrypt(test_cipher, 'keyword')
    print(f"Decrypted: {test_decrypt}")
    
    print("\n" + "=" * 70)