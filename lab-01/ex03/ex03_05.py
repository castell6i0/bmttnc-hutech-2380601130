from collections import Counter

words = input("Nhập danh sách các từ, cách nhau bằng dấu cách: ").split()
print("Số lần xuất hiện của các phần tử:", dict(Counter(words)))
