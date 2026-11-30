class A52Cipher:
    def __init__(self, key):
        if not isinstance(key, int):
            raise TypeError("key must be an integer")
        if not 0 <= key < (1 << 64):
            raise ValueError("key must be a 64-bit integer")

        self.key = [(key >> bit) & 1 for bit in range(63, -1, -1)]
        self.reset()

    def reset(self):
        # Initialize the LFSR with the 64-bit key
        self.lfsr = self.key[:19]

    def clock(self):
        # Perform one clock cycle on the LFSR
        feedback = (
            self.lfsr[17] ^ self.lfsr[16] ^ self.lfsr[13]
            ^ self.lfsr[11] ^ self.lfsr[10] ^ self.lfsr[7]
            ^ self.lfsr[5] ^ self.lfsr[4] ^ self.lfsr[2]
            ^ self.lfsr[1] ^ self.lfsr[0]
        )
        # Shift the bits in the LFSR
        self.lfsr = [feedback] + self.lfsr[:-1]

    def generate_keystream(self, length):
        # Generate keystream of specified length
        keystream = []
        for _ in range(length):
            output_bit = (
                self.lfsr[18] ^ self.lfsr[16] ^ self.lfsr[13]
                ^ self.lfsr[11] ^ self.lfsr[10] ^ self.lfsr[7]
                ^ self.lfsr[5] ^ self.lfsr[4] ^ self.lfsr[2]
                ^ self.lfsr[1] ^ self.lfsr[0]
            )
            keystream.append(output_bit)
            self.clock()
        return keystream

    def encrypt(self, plaintext):
        if not isinstance(plaintext, int):
            raise TypeError("plaintext must be an integer")
        if not 0 <= plaintext < (1 << 64):
            raise ValueError("plaintext must be a 64-bit integer")

        self.reset()
        plaintext_bits = [(plaintext >> bit) & 1 for bit in range(63, -1, -1)]
        keystream = self.generate_keystream(len(plaintext_bits))
        ciphertext = [
            plaintext_bit ^ keystream_bit
            for plaintext_bit, keystream_bit in zip(plaintext_bits, keystream)
        ]

        ciphertext_int = 0
        for bit in ciphertext:
            ciphertext_int = (ciphertext_int << 1) | bit
        return ciphertext_int

    def decrypt(self, ciphertext):
        # XOR encryption is symmetric
        return self.encrypt(ciphertext)


# Example Usage:
key_a5_2 = 0x0123456789ABCDEF
plaintext_a5_2 = 0x123456789ABCDEF0

a52_cipher = A52Cipher(key_a5_2)
ciphertext_a5_2 = a52_cipher.encrypt(plaintext_a5_2)
decrypted_text_a5_2 = a52_cipher.decrypt(ciphertext_a5_2)

print("Plaintext:", hex(plaintext_a5_2))
print("Encrypted:", hex(ciphertext_a5_2))
print("Decrypted:", hex(decrypted_text_a5_2))