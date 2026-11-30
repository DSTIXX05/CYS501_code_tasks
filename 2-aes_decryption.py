from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad


secret_key=b"\x13\x9f\xa3\xc4'7 \xde\xe7D<\xd5\x07\x19\xa0J"
cipher_text=b'\x97\xd6\x9fK\xd2.\x89do\xd5THN\xda \x8e\x98\xc1J\xc1\xb1\x0e\xedJ\xe5\xd0|f\x93Y\x90\x0c'
# Using the same secret key, create a new AES cipher object for decryption
cipher_decrypt = AES.new(secret_key, AES.MODE_ECB)

# Decrypt the ciphertext
decrypted_text = unpad(cipher_decrypt.decrypt(cipher_text), AES.block_size)

# Convert bytes to string for human-readable output
decrypted_text_str = decrypted_text.decode('utf-8')

# Print the decrypted plaintext
print("Decrypted Text:", decrypted_text_str)