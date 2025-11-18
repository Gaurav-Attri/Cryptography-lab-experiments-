import random
from math import gcd

def is_prime(n, k=5):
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
    while True:
        p = random.randint(2**(bits-1), 2**bits - 1)
        if is_prime(p):
            return p

def primitive_root(p):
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

def generate_keys():
    p = generate_prime()
    g = primitive_root(p)
    x = random.randint(2, p - 2)
    h = pow(g, x, p)
    return (p, g, h), x

def encrypt(public_key, message):
    p, g, h = public_key
    y = random.randint(2, p - 2)
    c1 = pow(g, y, p)
    s = pow(h, y, p)
    c2 = (message * s) % p
    return c1, c2

def decrypt(private_key, public_key, ciphertext):
    p = public_key[0]
    x = private_key
    c1, c2 = ciphertext
    s = pow(c1, x, p)
    s_inv = pow(s, p - 2, p)
    message = (c2 * s_inv) % p
    return message

print("=== ElGamal Cryptosystem ===\n")
print("Generating keys...")
public_key, private_key = generate_keys()
p, g, h = public_key

print(f"\nPublic Key:")
print(f"  Prime (p): {p}")
print(f"  Generator (g): {g}")
print(f"  h = g^x mod p: {h}")
print(f"\nPrivate Key (x): {private_key}")

message = input("\nEnter message: ")
print(f"\nOriginal Message: {message}")

# Encrypt each character
encrypted_chars = []
for char in message:
    ascii_val = ord(char)
    ciphertext = encrypt(public_key, ascii_val)
    encrypted_chars.append(ciphertext)

print(f"Encrypted: {encrypted_chars}")

# Decrypt each character
decrypted_message = ""
for ciphertext in encrypted_chars:
    decrypted_val = decrypt(private_key, public_key, ciphertext)
    decrypted_message += chr(decrypted_val)

print(f"Decrypted Message: {decrypted_message}")
print(f"\nVerification: {'SUCCESS' if message == decrypted_message else 'FAILED'}")