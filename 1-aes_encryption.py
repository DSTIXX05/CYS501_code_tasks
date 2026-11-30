#Step one, python -m pip install pycryptodome
#or 
#pip install cryptography

from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

# Sample plaintext and secret key
plaintext = b'This is a secret message'
# secret_key = get_random_bytes(16)  # AES-128 key
secret_key=b"\x13\x9f\xa3\xc4'7 \xde\xe7D<\xd5\x07\x19\xa0J" #generated from the previous line of code.


# Create an AES cipher object in ECB mode
cipher = AES.new(secret_key, AES.MODE_ECB)

# Encrypt the plaintext
cipher_text = cipher.encrypt(pad(plaintext, AES.block_size))

# Print the ciphertext
print("Secret key:", secret_key)
print("Ciphertext:", cipher_text)