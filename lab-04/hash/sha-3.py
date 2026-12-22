import hashlib

text = input("Nhập chuỗi văn bản: ")
print("Chuỗi văn bản đã nhập:", text)
print("SHA-3 Hash:", hashlib.sha3_256(text.encode("utf-8")).hexdigest())
