from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
def ecdsa_sign(private_key, message):
    # Generate a signature for the message using the private key
    signature = private_key.sign(
        message,
        ec.ECDSA(hashes.SHA256())
    )
    return signature
def ecdsa_verify(public_key, message, signature):
    # Verify the signature for the given message using the public key
    try:
        public_key.verify(
            signature,
            message,
            ec.ECDSA(hashes.SHA256())
        )
        return True  # Signature is valid
    except Exception:
        return False  # Signature is invalid
# Example Usage:
# Generate private and public keys
private_key = ec.generate_private_key(ec.SECP256R1(), default_backend())
public_key = private_key.public_key()
# Sign a message
message_to_sign = b"Hello, ECDSA!"
signature = ecdsa_sign(private_key, message_to_sign)
# Verify the signature
is_signature_valid = ecdsa_verify(public_key, message_to_sign, signature)
# Output results
print("Original Message:", message_to_sign.decode())
print("Signature:", signature.hex())
print("Is Signature Valid?", is_signature_valid)