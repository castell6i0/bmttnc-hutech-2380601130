import os
import rsa

KEY_DIR = os.path.join(os.path.dirname(__file__), "keys")


class RSACipher:
    def generate_keys(self):
        public_key, private_key = rsa.newkeys(1024)
        os.makedirs(KEY_DIR, exist_ok=True)
        with open(os.path.join(KEY_DIR, "privateKey.pem"), "wb") as f:
            f.write(private_key.save_pkcs1("PEM"))
        with open(os.path.join(KEY_DIR, "publicKey.pem"), "wb") as f:
            f.write(public_key.save_pkcs1("PEM"))

    def load_keys(self):
        with open(os.path.join(KEY_DIR, "privateKey.pem"), "rb") as f:
            private_key = rsa.PrivateKey.load_pkcs1(f.read())
        with open(os.path.join(KEY_DIR, "publicKey.pem"), "rb") as f:
            public_key = rsa.PublicKey.load_pkcs1(f.read())
        return private_key, public_key

    def encrypt(self, message, key):
        return rsa.encrypt(message.encode("utf-8"), key)

    def decrypt(self, ciphertext, key):
        return rsa.decrypt(ciphertext, key).decode("utf-8")

    def sign(self, message, key):
        return rsa.sign(message.encode("utf-8"), key, "SHA-256")

    def verify(self, message, signature, key):
        try:
            rsa.verify(message.encode("utf-8"), signature, key)
            return True
        except rsa.VerificationError:
            return False
