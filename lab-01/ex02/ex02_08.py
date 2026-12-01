s = input("Nhập các số nhị phân 4 chữ số, cách nhau bằng dấu phẩy: ")
print(",".join(b for b in map(str.strip, s.split(",")) if int(b, 2) % 5 == 0))
