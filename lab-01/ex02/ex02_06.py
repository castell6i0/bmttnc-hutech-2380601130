x = int(input("Nhập X: "))
y = int(input("Nhập Y: "))
print([[i * j for j in range(y)] for i in range(x)])
