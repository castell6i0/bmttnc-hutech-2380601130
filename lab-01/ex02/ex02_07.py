print("Nhập các dòng (nhấn Enter ở dòng trống để kết thúc):")
lines = list(iter(input, ""))
print("Kết quả:")
for line in lines:
    print(line.upper())
