import rsa
from flask import Flask, request, jsonify
from cipher.rsa import RSACipher
from cipher.ecc import ECCCipher

app = Flask(__name__)


@app.errorhandler(KeyError)
@app.errorhandler(ValueError)
@app.errorhandler(TypeError)
@app.errorhandler(FileNotFoundError)
@app.errorhandler(rsa.pkcs1.CryptoError)
def bad_request(error):
    if isinstance(error, FileNotFoundError):
        return jsonify({"error": "Keys not found, generate keys first"}), 400
    return jsonify({"error": f"{type(error).__name__}: {error}"}), 400


# RSA CIPHER ALGORITHM
rsa_cipher = RSACipher()


def rsa_key(key_type):
    private_key, public_key = rsa_cipher.load_keys()
    if key_type not in ("public", "private"):
        raise ValueError("Invalid key type")
    return public_key if key_type == "public" else private_key


@app.route("/api/rsa/generate_keys", methods=["GET"])
def rsa_generate_keys():
    rsa_cipher.generate_keys()
    return jsonify({"message": "Keys generated successfully"})


@app.route("/api/rsa/encrypt", methods=["POST"])
def rsa_encrypt():
    data = request.json
    encrypted_message = rsa_cipher.encrypt(data["message"], rsa_key(data["key_type"]))
    return jsonify({"encrypted_message": encrypted_message.hex()})


@app.route("/api/rsa/decrypt", methods=["POST"])
def rsa_decrypt():
    data = request.json
    if data["key_type"] != "private":
        raise ValueError("Decryption requires the private key")
    decrypted_message = rsa_cipher.decrypt(bytes.fromhex(data["ciphertext"]), rsa_key("private"))
    return jsonify({"decrypted_message": decrypted_message})


@app.route("/api/rsa/sign", methods=["POST"])
def rsa_sign_message():
    data = request.json
    private_key, _ = rsa_cipher.load_keys()
    return jsonify({"signature": rsa_cipher.sign(data["message"], private_key).hex()})


@app.route("/api/rsa/verify", methods=["POST"])
def rsa_verify_signature():
    data = request.json
    _, public_key = rsa_cipher.load_keys()
    is_verified = rsa_cipher.verify(data["message"], bytes.fromhex(data["signature"]), public_key)
    return jsonify({"is_verified": is_verified})


# ECC CIPHER ALGORITHM
ecc_cipher = ECCCipher()


@app.route("/api/ecc/generate_keys", methods=["GET"])
def ecc_generate_keys():
    ecc_cipher.generate_keys()
    return jsonify({"message": "Keys generated successfully"})


@app.route("/api/ecc/sign", methods=["POST"])
def ecc_sign_message():
    data = request.json
    private_key, _ = ecc_cipher.load_keys()
    return jsonify({"signature": ecc_cipher.sign(data["message"], private_key).hex()})


@app.route("/api/ecc/verify", methods=["POST"])
def ecc_verify_signature():
    data = request.json
    _, public_key = ecc_cipher.load_keys()
    is_verified = ecc_cipher.verify(data["message"], bytes.fromhex(data["signature"]), public_key)
    return jsonify({"is_verified": is_verified})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
