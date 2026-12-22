import hashlib

data_to_hash = input("Nhập dữ liệu để hash bằng SHA-256: ")
print("Giá trị hash SHA-256:", hashlib.sha256(data_to_hash.encode("utf-8")).hexdigest())
