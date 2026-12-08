from string import ascii_uppercase


class PlayFairCipher:
    def create_playfair_matrix(self, key):
        letters = []
        for letter in self._normalize(key) + ascii_uppercase.replace("J", ""):
            if letter not in letters:
                letters.append(letter)
        return [letters[i:i + 5] for i in range(0, 25, 5)]

    def find_letter_coords(self, matrix, letter):
        for row in range(len(matrix)):
            for col in range(len(matrix[row])):
                if matrix[row][col] == letter:
                    return row, col
        raise ValueError(f"Letter {letter} is not in the matrix")

    def playfair_encrypt(self, plain_text, matrix):
        text = self._normalize(plain_text)
        pairs = []
        i = 0
        while i < len(text):
            first = text[i]
            second = text[i + 1] if i + 1 < len(text) else "X"
            if first == second:
                second = "X"
                i += 1
            else:
                i += 2
            pairs.append(first + second)
        return "".join(self._transform(pair, matrix, 1) for pair in pairs)

    def playfair_decrypt(self, cipher_text, matrix):
        text = self._normalize(cipher_text)
        if len(text) % 2:
            raise ValueError("Cipher text must have an even number of letters")
        decrypted = "".join(self._transform(text[i:i + 2], matrix, -1) for i in range(0, len(text), 2))
        return self._remove_padding(decrypted)

    def _normalize(self, text):
        return "".join(letter for letter in text.upper().replace("J", "I") if letter in ascii_uppercase)

    def _transform(self, pair, matrix, step):
        row1, col1 = self.find_letter_coords(matrix, pair[0])
        row2, col2 = self.find_letter_coords(matrix, pair[1])
        if row1 == row2:
            return matrix[row1][(col1 + step) % 5] + matrix[row2][(col2 + step) % 5]
        if col1 == col2:
            return matrix[(row1 + step) % 5][col1] + matrix[(row2 + step) % 5][col2]
        return matrix[row1][col2] + matrix[row2][col1]

    def _remove_padding(self, text):
        if text.endswith("X"):
            text = text[:-1]
        plain = []
        for i, letter in enumerate(text):
            is_filler = letter == "X" and i % 2 == 1 and i + 1 < len(text) and text[i - 1] == text[i + 1]
            if not is_filler:
                plain.append(letter)
        return "".join(plain)
