from string import ascii_letters, ascii_uppercase


class VigenereCipher:
    def vigenere_encrypt(self, plain_text, key):
        return self._shift(plain_text, key, 1)

    def vigenere_decrypt(self, encrypted_text, key):
        return self._shift(encrypted_text, key, -1)

    def _shift(self, text, key, direction):
        key_shifts = [ord(k) - ord("A") for k in key.upper() if k in ascii_uppercase]
        if not key_shifts:
            raise ValueError("Key must contain at least one letter A-Z")
        output = []
        key_index = 0
        for char in text:
            if char in ascii_letters:
                base = ord("A") if char.isupper() else ord("a")
                shift = key_shifts[key_index % len(key_shifts)] * direction
                output.append(chr((ord(char) - base + shift) % 26 + base))
                key_index += 1
            else:
                output.append(char)
        return "".join(output)
