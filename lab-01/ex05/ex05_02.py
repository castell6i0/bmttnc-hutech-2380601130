import re

s = input("Nhập chuỗi: ")
numbers = [int(n) for n in re.findall(r"-?\d+", s)]
print("Giá trị dương:", sum(n for n in numbers if n > 0))
print("Giá trị âm:", sum(n for n in numbers if n < 0))
