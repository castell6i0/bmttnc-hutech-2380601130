import hashlib

text = input("Nhập chuỗi văn bản: ")
print("Chuỗi văn bản đã nhập:", text)
print("BLAKE2 Hash:", hashlib.blake2b(text.encode("utf-8")).hexdigest())
