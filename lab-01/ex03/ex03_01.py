numbers = list(map(int, input("Nhập danh sách các số, cách nhau bằng dấu phẩy: ").split(",")))
print("Tổng các số chẵn trong List là:", sum(n for n in numbers if n % 2 == 0))
