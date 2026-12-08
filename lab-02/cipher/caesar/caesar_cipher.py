from cipher.caesar import ALPHABET


class CaesarCipher:
    def __init__(self):
        self.alphabet = ALPHABET

    def encrypt_text(self, text: str, key: int) -> str:
        return self._shift(text, key)

    def decrypt_text(self, text: str, key: int) -> str:
        return self._shift(text, -key)

    def _shift(self, text: str, key: int) -> str:
        alphabet_len = len(self.alphabet)
        output = []
        for letter in text.upper():
            if letter in self.alphabet:
                letter = self.alphabet[(self.alphabet.index(letter) + key) % alphabet_len]
            output.append(letter)
        return "".join(output)
