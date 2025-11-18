import random

def power_mod(base, exponent, modulus):
    """Calculate (base^exponent) % modulus efficiently"""
    result = 1
    base = base % modulus
    while exponent > 0:
        if exponent % 2 == 1:
            result = (result * base) % modulus
        exponent = exponent >> 1
        base = (base * base) % modulus
    return result

def rabin_miller_test(n, k=5):
    """
    Rabin-Miller Primality Test
    n: number to test for primality
    k: number of rounds (higher k = more accuracy)
    Returns: True if probably prime, False if composite
    """
    # Handle special cases
    if n < 2:
        return False
    if n == 2 or n == 3:
        return True
    if n % 2 == 0:
        return False
    
    # Write n-1 as 2^r * d where d is odd
    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2
    
    # Witness loop - perform k rounds
    for _ in range(k):
        # Pick a random witness a in range [2, n-2]
        a = random.randint(2, n - 2)
        
        # Compute x = a^d mod n
        x = power_mod(a, d, n)
        
        # If x = 1 or x = n-1, continue to next witness
        if x == 1 or x == n - 1:
            continue
        
        # Repeat r-1 times
        composite = True
        for _ in range(r - 1):
            x = power_mod(x, 2, n)
            if x == n - 1:
                composite = False
                break
        
        # If we never found x = n-1, n is composite
        if composite:
            return False
    
    # If all witnesses passed, n is probably prime
    return True

def main():
    print("=== Rabin-Miller Primality Test ===\n")
    
    n = int(input("Enter a number to test for primality: "))
    k = int(input("Enter number of test rounds (recommended 5-10): "))
    
    print(f"\nTesting {n} for primality...")
    print(f"Number of rounds: {k}\n")
    
    is_prime = rabin_miller_test(n, k)
    
    if is_prime:
        print(f"Result: {n} is PROBABLY PRIME")
        print(f"Probability of correctness: {1 - (1/(4**k)):.10f}")
    else:
        print(f"Result: {n} is COMPOSITE (definitely not prime)")

if __name__ == "__main__":
    main()