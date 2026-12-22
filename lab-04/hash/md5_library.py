import hashlib

input_string = input("Nhập chuỗi cần băm: ")
print(f"Mã băm MD5 của chuỗi '{input_string}' là: {hashlib.md5(input_string.encode('utf-8')).hexdigest()}")
