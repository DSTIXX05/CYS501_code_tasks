import random
from sympy import mod_inverse, isprime


def generate_keypair(bits):
    # Step 1: Choose two large prime numbers
    p = generate_prime(bits)
    q = generate_prime(bits)
    # Step 2: Compute n and Euler's totient function
    n = p * q
    phi_n = (p - 1) * (q - 1)
    # Step 3: Choose a public exponent e
    e = choose_public_exponent(phi_n)
    # Step 4: Compute the private exponent d
    d = mod_inverse(e, phi_n)
    # Public key (e, n), Private key (d, n)
    return ((e, n), (d, n))


def generate_prime(bits):
    while True:
        num = random.getrandbits(bits)
        if isprime(num):
            return num


def choose_public_exponent(phi_n):
    # Common choices for e include 65537 or a randomly selected prime
    e = 65537
    while True:
        if isprime(e) and 1 < e < phi_n and mod_inverse(e, phi_n):
            return e
        e = generate_prime(16)  # Choose a random prime if 65537 is not suitable


def encrypt(public_key, plaintext):
    e, n = public_key
    cipher_text = [pow(ord(char), e, n) for char in plaintext]
    return cipher_text


def decrypt(private_key, cipher_text):
    d, n = private_key
    decrypted_text = [chr(pow(char, d, n)) for char in cipher_text]
    return ''.join(decrypted_text)


def main():
    bits = 1024
    public_key, private_key = generate_keypair(bits)
    message = "Hello, RSA!"
    print(f"Original Message: {message}")
    cipher_text = encrypt(public_key, message)
    print(f"Ciphertext: {cipher_text}")
    decrypted_text = decrypt(private_key, cipher_text)
    print(f"Decrypted Message: {decrypted_text}")


if __name__ == "__main__":
    main()