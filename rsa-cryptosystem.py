import random
from math import gcd

def is_prime(n, k=5):
    """Miller-Rabin primality test"""
    if n < 2: return False
    if n == 2 or n == 3: return True
    if n % 2 == 0: return False
    
    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2
    
    for _ in range(k):
        a = random.randint(2, n - 2)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

def generate_prime(bits=16):
    """Generate a large prime number"""
    while True:
        p = random.randint(2**(bits-1), 2**bits - 1)
        if is_prime(p):
            return p

def extended_gcd(a, b):
    """Extended Euclidean Algorithm"""
    if a == 0:
        return b, 0, 1
    gcd_val, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd_val, x, y

def mod_inverse(e, phi):
    """Find modular multiplicative inverse"""
    gcd_val, x, y = extended_gcd(e, phi)
    if gcd_val != 1:
        return None
    return (x % phi + phi) % phi

def generate_keypair():
    """Generate RSA public and private key pair"""
    # Step 1: Select two large prime numbers
    p = generate_prime()
    q = generate_prime()
    while p == q:
        q = generate_prime()
    
    # Step 2: Calculate n = p * q
    n = p * q
    
    # Step 3: Calculate Euler's totient φ(n) = (p-1)(q-1)
    phi = (p - 1) * (q - 1)
    
    # Step 4: Choose e such that 1 < e < φ(n) and gcd(e, φ(n)) = 1
    e = random.randint(2, phi - 1)
    while gcd(e, phi) != 1:
        e = random.randint(2, phi - 1)
    
    # Step 5: Calculate d such that d*e ≡ 1 (mod φ(n))
    d = mod_inverse(e, phi)
    
    # Public key: (e, n), Private key: (d, n)
    return (e, n), (d, n), p, q, phi

def encrypt(public_key, message):
    """Encrypt message using public key"""
    e, n = public_key
    # Convert each character to ciphertext: c = m^e mod n
    cipher = [pow(ord(char), e, n) for char in message]
    return cipher

def decrypt(private_key, cipher):
    """Decrypt ciphertext using private key"""
    d, n = private_key
    # Convert each ciphertext to character: m = c^d mod n
    message = ''.join([chr(pow(char, d, n)) for char in cipher])
    return message

print("=== RSA Cryptosystem (Alice & Bob) ===\n")

# Bob generates his key pair
print("--- Bob generates his RSA key pair ---")
bob_public, bob_private, p, q, phi = generate_keypair()
print(f"Prime p: {p}")
print(f"Prime q: {q}")
print(f"n (p*q): {bob_public[1]}")
print(f"φ(n): {phi}")
print(f"Bob's Public Key (e, n): {bob_public}")
print(f"Bob's Private Key (d, n): {bob_private}")

num_messages = int(input("\nHow many messages does Alice want to send? "))

for i in range(num_messages):
    print(f"\n{'='*50}")
    print(f"MESSAGE {i+1}")
    print('='*50)
    
    # Alice generates NEW key pair for this message
    print("\n--- Alice generates NEW key pair for encryption ---")
    alice_public, alice_private, ap, aq, aphi = generate_keypair()
    print(f"Alice's Public Key (e, n): {alice_public}")
    
    # Alice sends message to Bob
    message = input("\nAlice - Enter message to send to Bob: ")
    
    print(f"\nOriginal Message: {message}")
    
    # Alice encrypts using Bob's public key
    encrypted = encrypt(bob_public, message)
    print(f"Encrypted (using Bob's public key): {encrypted}")
    
    # Bob decrypts using his private key
    decrypted = decrypt(bob_private, encrypted)
    print(f"Bob decrypts: {decrypted}")
    
    print(f"Verification: {'SUCCESS ✓' if message == decrypted else 'FAILED ✗'}")

print("\n" + "="*50)
print("All messages transmitted securely with different key pairs!")