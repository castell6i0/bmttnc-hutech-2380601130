gio = float(input("Nhập số giờ làm mỗi tuần: "))
luong = float(input("Nhập lương theo giờ tiêu chuẩn: "))
gio_chuan = 44
thuc_nhan = min(gio, gio_chuan) * luong + max(gio - gio_chuan, 0) * luong * 1.5
print("Số tiền thực nhận của nhân viên:", thuc_nhan)
