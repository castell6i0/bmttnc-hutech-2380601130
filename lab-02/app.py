from flask import Flask, render_template, request, abort
from markupsafe import escape
from cipher.caesar import CaesarCipher
from cipher.vigenere import VigenereCipher
from cipher.railfence import RailFenceCipher
from cipher.playfair import PlayFairCipher
from cipher.transposition import TranspositionCipher

app = Flask(__name__)

vigenere = VigenereCipher()
railfence = RailFenceCipher()
playfair = PlayFairCipher()
transposition = TranspositionCipher()

CIPHERS = {
    "vigenere": {
        "title": "VIGENÈRE CIPHER",
        "key_type": "text",
        "encrypt": vigenere.vigenere_encrypt,
        "decrypt": vigenere.vigenere_decrypt,
    },
    "railfence": {
        "title": "RAIL FENCE CIPHER",
        "key_type": "number",
        "encrypt": lambda text, key: railfence.rail_fence_encrypt(text, int(key)),
        "decrypt": lambda text, key: railfence.rail_fence_decrypt(text, int(key)),
    },
    "playfair": {
        "title": "PLAYFAIR CIPHER",
        "key_type": "text",
        "encrypt": lambda text, key: playfair.playfair_encrypt(text, playfair.create_playfair_matrix(key)),
        "decrypt": lambda text, key: playfair.playfair_decrypt(text, playfair.create_playfair_matrix(key)),
    },
    "transposition": {
        "title": "TRANSPOSITION CIPHER",
        "key_type": "number",
        "encrypt": lambda text, key: transposition.encrypt(text, int(key)),
        "decrypt": lambda text, key: transposition.decrypt(text, int(key)),
    },
}


def result_page(text, key, label, output):
    return f"text: {escape(text)}<br/>key: {escape(key)}<br/>{label} text: {escape(output)}"


def find_cipher(name):
    if name not in CIPHERS:
        abort(404)
    return CIPHERS[name]


@app.errorhandler(ValueError)
def bad_request(error):
    return f"error: {escape(error)}", 400


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/caesar")
def caesar():
    return render_template("caesar.html")


@app.route("/encrypt", methods=["POST"])
def caesar_encrypt():
    text = request.form["inputPlainText"]
    key = int(request.form["inputKeyPlain"])
    encrypted_text = CaesarCipher().encrypt_text(text, key)
    return result_page(text, key, "encrypted", encrypted_text)


@app.route("/decrypt", methods=["POST"])
def caesar_decrypt():
    text = request.form["inputCipherText"]
    key = int(request.form["inputKeyCipher"])
    decrypted_text = CaesarCipher().decrypt_text(text, key)
    return result_page(text, key, "decrypted", decrypted_text)


@app.route("/<name>")
def cipher_page(name):
    return render_template("cipher.html", name=name, cipher=find_cipher(name))


@app.route("/<name>/encrypt", methods=["POST"])
def cipher_encrypt(name):
    text = request.form["inputPlainText"]
    key = request.form["inputKeyPlain"]
    return result_page(text, key, "encrypted", find_cipher(name)["encrypt"](text, key))


@app.route("/<name>/decrypt", methods=["POST"])
def cipher_decrypt(name):
    text = request.form["inputCipherText"]
    key = request.form["inputKeyCipher"]
    return result_page(text, key, "decrypted", find_cipher(name)["decrypt"](text, key))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=True)
