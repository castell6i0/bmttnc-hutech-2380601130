def la_so_nguyen_to(n):
    return n > 1 and all(n % i for i in range(2, int(n ** 0.5) + 1))


n = int(input("Nhập một số: "))
print(n, "là số nguyên tố" if la_so_nguyen_to(n) else "không phải là số nguyên tố")
