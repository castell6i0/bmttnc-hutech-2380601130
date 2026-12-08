class TranspositionCipher:
    def encrypt(self, text, key):
        return "".join(text[index] for index in self._read_order(len(text), key))

    def decrypt(self, text, key):
        plain = [""] * len(text)
        for symbol, index in zip(text, self._read_order(len(text), key)):
            plain[index] = symbol
        return "".join(plain)

    def _read_order(self, length, key):
        if key < 1:
            raise ValueError("Key must be at least 1")
        return [pointer for col in range(key) for pointer in range(col, length, key)]
