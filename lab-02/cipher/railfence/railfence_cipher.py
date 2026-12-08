class RailFenceCipher:
    def rail_fence_encrypt(self, plain_text, num_rails):
        order = self._read_order(len(plain_text), num_rails)
        return "".join(plain_text[index] for index in order)

    def rail_fence_decrypt(self, cipher_text, num_rails):
        plain = [""] * len(cipher_text)
        for char, index in zip(cipher_text, self._read_order(len(cipher_text), num_rails)):
            plain[index] = char
        return "".join(plain)

    def _read_order(self, length, num_rails):
        if num_rails < 1:
            raise ValueError("Number of rails must be at least 1")
        cycle = max(2 * (num_rails - 1), 1)
        rail_of = [min(i % cycle, cycle - i % cycle) for i in range(length)]
        return sorted(range(length), key=lambda index: rail_of[index])
