import random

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

def generate_prime(bits=10):
    """Generate a prime number"""
    while True:
        p = random.randint(2**(bits-1), 2**bits - 1)
        if is_prime(p):
            return p

def primitive_root(p):
    """Find a primitive root (generator) for prime p"""
    if p == 2: return 1
    factors = []
    phi = p - 1
    n = phi
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            factors.append(i)
            while n % i == 0:
                n //= i
    if n > 1:
        factors.append(n)
    
    for g in range(2, p):
        if all(pow(g, phi // factor, p) != 1 for factor in factors):
            return g
    return 2

def encrypt_message(message, key):
    """Simple encryption using XOR with key"""
    encrypted = ''.join(chr(ord(char) ^ key) for char in message)
    return encrypted

def decrypt_message(encrypted, key):
    """Decrypt message using XOR with key"""
    decrypted = ''.join(chr(ord(char) ^ key) for char in encrypted)
    return decrypted

print("=== Diffie-Hellman Key Exchange ===\n")

# Step 1: Generate public parameters (p and g)
print("Step 1: Generating public parameters...")
p = generate_prime()
g = primitive_root(p)
print(f"Prime (p): {p}")
print(f"Primitive root (g): {g}")

# Step 2: User A generates private key and public key
print("\n--- User A ---")
a_private = int(input("User A - Enter your private key (or press Enter for random): ") or random.randint(2, p-2))
a_public = pow(g, a_private, p)
print(f"Private key: {a_private}")
print(f"Public key: {a_public}")

# Step 3: User B generates private key and public key
print("\n--- User B ---")
b_private = int(input("User B - Enter your private key (or press Enter for random): ") or random.randint(2, p-2))
b_public = pow(g, b_private, p)
print(f"Private key: {b_private}")
print(f"Public key: {b_public}")

# Step 4: Exchange public keys and compute shared secret
print("\n--- Key Exchange ---")
print(f"User A receives B's public key: {b_public}")
print(f"User B receives A's public key: {a_public}")

shared_key_A = pow(b_public, a_private, p)
shared_key_B = pow(a_public, b_private, p)

print(f"\nUser A computes shared key: {shared_key_A}")
print(f"User B computes shared key: {shared_key_B}")
print(f"Keys match: {shared_key_A == shared_key_B} ✓")

# Step 5: Use shared key for encryption/decryption
print("\n--- Secure Communication ---")
message = input("\nUser A - Enter message to send: ")

encrypted = encrypt_message(message, shared_key_A)
print(f"Encrypted message: {repr(encrypted)}")

decrypted = decrypt_message(encrypted, shared_key_B)
print(f"User B decrypts: {decrypted}")

print(f"\nVerification: {'SUCCESS ✓' if message == decrypted else 'FAILED ✗'}")