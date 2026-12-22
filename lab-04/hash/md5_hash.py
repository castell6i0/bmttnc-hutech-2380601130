import math

# RFC 1321: rotation amounts and constants of the 64 steps
SHIFTS = [7, 12, 17, 22] * 4 + [5, 9, 14, 20] * 4 + [4, 11, 16, 23] * 4 + [6, 10, 15, 21] * 4
CONSTANTS = [int(abs(math.sin(i + 1)) * 2**32) for i in range(64)]


def left_rotate(value, shift):
    return ((value << shift) | (value >> (32 - shift))) & 0xFFFFFFFF


def md5(message):
    # Khởi tạo các biến ban đầu
    a, b, c, d = 0x67452301, 0xEFCDAB89, 0x98BADCFE, 0x10325476

    # Tiền xử lý: thêm bit 1, đệm 0, rồi thêm độ dài gốc tính bằng bit
    bit_length = len(message) * 8 % 2**64
    message += b"\x80"
    message += b"\x00" * ((56 - len(message)) % 64)
    message += bit_length.to_bytes(8, "little")

    # Chia chuỗi thành các block 512-bit
    for i in range(0, len(message), 64):
        words = [int.from_bytes(message[j:j + 4], "little") for j in range(i, i + 64, 4)]
        a0, b0, c0, d0 = a, b, c, d

        # Vòng lặp chính của thuật toán MD5
        for j in range(64):
            if j < 16:
                f = (b & c) | (~b & d)
                g = j
            elif j < 32:
                f = (d & b) | (~d & c)
                g = (5 * j + 1) % 16
            elif j < 48:
                f = b ^ c ^ d
                g = (3 * j + 5) % 16
            else:
                f = c ^ (b | (~d & 0xFFFFFFFF))
                g = (7 * j) % 16

            rotated = left_rotate((a + f + CONSTANTS[j] + words[g]) & 0xFFFFFFFF, SHIFTS[j])
            a, b, c, d = d, (b + rotated) & 0xFFFFFFFF, b, c

        a = (a + a0) & 0xFFFFFFFF
        b = (b + b0) & 0xFFFFFFFF
        c = (c + c0) & 0xFFFFFFFF
        d = (d + d0) & 0xFFFFFFFF

    return b"".join(x.to_bytes(4, "little") for x in (a, b, c, d)).hex()


if __name__ == "__main__":
    input_string = input("Nhập chuỗi cần băm: ")
    print(f"Mã băm MD5 của chuỗi '{input_string}' là: {md5(input_string.encode('utf-8'))}")
