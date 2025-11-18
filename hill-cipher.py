def mod_inverse(a, m):
    """Find modular multiplicative inverse"""
    a = a % m
    for i in range(1, m):
        if (a * i) % m == 1:
            return i
    return None

def determinant_2x2(matrix):
    """Calculate determinant of 2x2 matrix"""
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]

def determinant_3x3(matrix):
    """Calculate determinant of 3x3 matrix"""
    return (matrix[0][0] * (matrix[1][1] * matrix[2][2] - matrix[1][2] * matrix[2][1]) -
            matrix[0][1] * (matrix[1][0] * matrix[2][2] - matrix[1][2] * matrix[2][0]) +
            matrix[0][2] * (matrix[1][0] * matrix[2][1] - matrix[1][1] * matrix[2][0]))

def matrix_inverse_2x2(matrix):
    """Calculate inverse of 2x2 matrix mod 26"""
    det = determinant_2x2(matrix) % 26
    det_inv = mod_inverse(det, 26)
    if det_inv is None:
        raise ValueError(f"Matrix not invertible (det={det})")
    
    adjugate = [[matrix[1][1], -matrix[0][1]], [-matrix[1][0], matrix[0][0]]]
    inverse = [[(det_inv * adjugate[i][j]) % 26 for j in range(2)] for i in range(2)]
    return inverse

def matrix_inverse_3x3(matrix):
    """Calculate inverse of 3x3 matrix mod 26"""
    det = determinant_3x3(matrix) % 26
    det_inv = mod_inverse(det, 26)
    if det_inv is None:
        raise ValueError(f"Matrix not invertible (det={det})")
    
    # Calculate cofactor matrix
    cofactor = [[0]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            minor = [[matrix[r][c] for c in range(3) if c != j] for r in range(3) if r != i]
            cofactor[i][j] = ((-1)**(i+j)) * (minor[0][0]*minor[1][1] - minor[0][1]*minor[1][0])
    
    # Transpose and multiply by det_inv
    inverse = [[(det_inv * cofactor[j][i]) % 26 for j in range(3)] for i in range(3)]
    return inverse

def matrix_mult(matrix, vector):
    """Multiply matrix by vector"""
    size = len(matrix)
    return [(sum(matrix[i][j] * vector[j] for j in range(size))) % 26 for i in range(size)]

def encrypt(plaintext, key_matrix):
    """Encrypt using Hill cipher"""
    size = len(key_matrix)
    text = plaintext.replace(' ', '').lower()
    while len(text) % size != 0:
        text += 'x'
    
    result = ""
    for i in range(0, len(text), size):
        block = [ord(text[i+j]) - ord('a') for j in range(size)]
        cipher_block = matrix_mult(key_matrix, block)
        result += ''.join(chr(num + ord('A')) for num in cipher_block)
    return result

def decrypt(ciphertext, key_matrix):
    """Decrypt using Hill cipher"""
    size = len(key_matrix)
    text = ciphertext.replace(' ', '').upper()
    
    if size == 2:
        inverse = matrix_inverse_2x2(key_matrix)
    else:
        inverse = matrix_inverse_3x3(key_matrix)
    
    result = ""
    for i in range(0, len(text), size):
        block = [ord(text[i+j]) - ord('A') for j in range(size)]
        plain_block = matrix_mult(inverse, block)
        result += ''.join(chr(num + ord('a')) for num in plain_block)
    return result

def display_matrix(matrix, title):
    """Display matrix"""
    print(f"\n{title}:")
    for row in matrix:
        print("  ".join(f"{val:3d}" for val in row))

# Main Program
if __name__ == "__main__":
    print("="*70)
    print("HILL CIPHER - LAB EXPERIMENT")
    print("="*70)
    
    while True:
        print("\n1. Encrypt (2x2)  2. Encrypt (3x3)")
        print("3. Decrypt (2x2)  4. Decrypt (3x3)")
        print("5. Example        6. Exit")
        
        choice = input("\nChoice (1-6): ").strip()
        
        if choice in ['1', '2']:
            size = 2 if choice == '1' else 3
            plaintext = input(f"\nPlaintext: ").strip()
            
            print(f"\nEnter {size}x{size} key matrix:")
            key = [[int(input(f"key[{i}][{j}]: ")) for j in range(size)] for i in range(size)]
            
            display_matrix(key, "Key Matrix")
            
            try:
                inverse = matrix_inverse_2x2(key) if size == 2 else matrix_inverse_3x3(key)
                display_matrix(inverse, "Inverse Matrix (mod 26)")
                
                det = (determinant_2x2(key) if size == 2 else determinant_3x3(key)) % 26
                print(f"\nDeterminant: {det}, Inverse: {mod_inverse(det, 26)}")
                
                ciphertext = encrypt(plaintext, key)
                print(f"\nPlaintext: {plaintext}\nCiphertext: {ciphertext}")
            except ValueError as e:
                print(f"\nError: {e}")
        
        elif choice in ['3', '4']:
            size = 2 if choice == '3' else 3
            ciphertext = input(f"\nCiphertext: ").strip()
            
            print(f"\nEnter {size}x{size} key matrix:")
            key = [[int(input(f"key[{i}][{j}]: ")) for j in range(size)] for i in range(size)]
            
            display_matrix(key, "Key Matrix")
            
            try:
                inverse = matrix_inverse_2x2(key) if size == 2 else matrix_inverse_3x3(key)
                display_matrix(inverse, "Inverse Matrix (mod 26)")
                
                plaintext = decrypt(ciphertext, key)
                print(f"\nCiphertext: {ciphertext}\nPlaintext: {plaintext}")
            except ValueError as e:
                print(f"\nError: {e}")
        
        elif choice == '5':
            print("\n--- EXAMPLE 1: 2x2 Matrix ---")
            key_2x2 = [[3, 3], [2, 5]]
            display_matrix(key_2x2, "Key Matrix")
            inv_2x2 = matrix_inverse_2x2(key_2x2)
            display_matrix(inv_2x2, "Inverse Matrix")
            
            plain = "help"
            cipher = encrypt(plain, key_2x2)
            decrypted = decrypt(cipher, key_2x2)
            print(f"\nPlaintext: {plain}\nCiphertext: {cipher}\nDecrypted: {decrypted}")
            
            print("\n--- EXAMPLE 2: 3x3 Matrix ---")
            key_3x3 = [[6, 24, 1], [13, 16, 10], [20, 17, 15]]
            display_matrix(key_3x3, "Key Matrix")
            inv_3x3 = matrix_inverse_3x3(key_3x3)
            display_matrix(inv_3x3, "Inverse Matrix")
            
            plain2 = "act"
            cipher2 = encrypt(plain2, key_3x3)
            decrypted2 = decrypt(cipher2, key_3x3)
            print(f"\nPlaintext: {plain2}\nCiphertext: {cipher2}\nDecrypted: {decrypted2}")
        
        elif choice == '6':
            print("\n" + "="*70)
            print("LAB EXPERIMENT COMPLETED")
            print("="*70)
            break
        
        else:
            print("\nInvalid choice!")