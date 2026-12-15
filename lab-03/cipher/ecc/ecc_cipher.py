import os
import ecdsa

KEY_DIR = os.path.join(os.path.dirname(__file__), "keys")


class ECCCipher:
    def generate_keys(self):
        sk = ecdsa.SigningKey.generate()  # private key
        vk = sk.get_verifying_key()  # public key derived from the private key
        os.makedirs(KEY_DIR, exist_ok=True)
        with open(os.path.join(KEY_DIR, "privateKey.pem"), "wb") as f:
            f.write(sk.to_pem())
        with open(os.path.join(KEY_DIR, "publicKey.pem"), "wb") as f:
            f.write(vk.to_pem())

    def load_keys(self):
        with open(os.path.join(KEY_DIR, "privateKey.pem"), "rb") as f:
            sk = ecdsa.SigningKey.from_pem(f.read())
        with open(os.path.join(KEY_DIR, "publicKey.pem"), "rb") as f:
            vk = ecdsa.VerifyingKey.from_pem(f.read())
        return sk, vk

    def sign(self, message, key):
        return key.sign(message.encode("utf-8"))

    def verify(self, message, signature, key):
        try:
            return key.verify(signature, message.encode("utf-8"))
        except ecdsa.BadSignatureError:
            return False
