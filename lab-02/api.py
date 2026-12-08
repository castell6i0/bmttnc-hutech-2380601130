from flask import Flask, request, jsonify
from cipher.caesar import CaesarCipher
from cipher.vigenere import VigenereCipher
from cipher.railfence import RailFenceCipher
from cipher.playfair import PlayFairCipher
from cipher.transposition import TranspositionCipher

app = Flask(__name__)

caesar_cipher = CaesarCipher()
vigenere_cipher = VigenereCipher()
railfence_cipher = RailFenceCipher()
playfair_cipher = PlayFairCipher()
transposition_cipher = TranspositionCipher()


@app.errorhandler(KeyError)
@app.errorhandler(ValueError)
@app.errorhandler(TypeError)
def bad_request(error):
    return jsonify({"error": str(error)}), 400


@app.route("/api/caesar/encrypt", methods=["POST"])
def caesar_encrypt():
    data = request.get_json()
    encrypted_text = caesar_cipher.encrypt_text(data["plain_text"], int(data["key"]))
    return jsonify({"encrypted_message": encrypted_text})


@app.route("/api/caesar/decrypt", methods=["POST"])
def caesar_decrypt():
    data = request.get_json()
    decrypted_text = caesar_cipher.decrypt_text(data["cipher_text"], int(data["key"]))
    return jsonify({"decrypted_message": decrypted_text})


@app.route("/api/vigenere/encrypt", methods=["POST"])
def vigenere_encrypt():
    data = request.get_json()
    encrypted_text = vigenere_cipher.vigenere_encrypt(data["plain_text"], data["key"])
    return jsonify({"encrypted_text": encrypted_text})


@app.route("/api/vigenere/decrypt", methods=["POST"])
def vigenere_decrypt():
    data = request.get_json()
    decrypted_text = vigenere_cipher.vigenere_decrypt(data["cipher_text"], data["key"])
    return jsonify({"decrypted_text": decrypted_text})


@app.route("/api/railfence/encrypt", methods=["POST"])
def railfence_encrypt():
    data = request.get_json()
    encrypted_text = railfence_cipher.rail_fence_encrypt(data["plain_text"], int(data["key"]))
    return jsonify({"encrypted_text": encrypted_text})


@app.route("/api/railfence/decrypt", methods=["POST"])
def railfence_decrypt():
    data = request.get_json()
    decrypted_text = railfence_cipher.rail_fence_decrypt(data["cipher_text"], int(data["key"]))
    return jsonify({"decrypted_text": decrypted_text})


@app.route("/api/playfair/creatematrix", methods=["POST"])
def playfair_creatematrix():
    data = request.get_json()
    playfair_matrix = playfair_cipher.create_playfair_matrix(data["key"])
    return jsonify({"playfair_matrix": playfair_matrix})


@app.route("/api/playfair/encrypt", methods=["POST"])
def playfair_encrypt():
    data = request.get_json()
    playfair_matrix = playfair_cipher.create_playfair_matrix(data["key"])
    encrypted_text = playfair_cipher.playfair_encrypt(data["plain_text"], playfair_matrix)
    return jsonify({"encrypted_text": encrypted_text})


@app.route("/api/playfair/decrypt", methods=["POST"])
def playfair_decrypt():
    data = request.get_json()
    playfair_matrix = playfair_cipher.create_playfair_matrix(data["key"])
    decrypted_text = playfair_cipher.playfair_decrypt(data["cipher_text"], playfair_matrix)
    return jsonify({"decrypted_text": decrypted_text})


@app.route("/api/transposition/encrypt", methods=["POST"])
def transposition_encrypt():
    data = request.get_json()
    encrypted_text = transposition_cipher.encrypt(data["plain_text"], int(data["key"]))
    return jsonify({"encrypted_text": encrypted_text})


@app.route("/api/transposition/decrypt", methods=["POST"])
def transposition_decrypt():
    data = request.get_json()
    decrypted_text = transposition_cipher.decrypt(data["cipher_text"], int(data["key"]))
    return jsonify({"decrypted_text": decrypted_text})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
