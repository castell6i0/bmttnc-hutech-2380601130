from QuanLySinhVien import QuanLySinhVien

MENU = """
CHUONG TRINH QUAN LY SINH VIEN
*************************** MENU ***************************
**  1. Them sinh vien.
**  2. Cap nhat thong tin sinh vien boi ID.
**  3. Xoa sinh vien boi ID.
**  4. Tim kiem sinh vien theo ten.
**  5. Sap xep sinh vien theo diem trung binh.
**  6. Sap xep sinh vien theo ten chuyen nganh.
**  7. Hien thi danh sach sinh vien.
**  0. Thoat
************************************************************"""

qlsv = QuanLySinhVien()
while True:
    print(MENU)
    key = input("Nhap tuy chon: ").strip()
    try:
        if key == "0":
            break
        elif key == "1":
            qlsv.themSinhVien()
            print("Them sinh vien thanh cong!")
        elif key in {"2", "3", "4", "5", "6", "7"} and not qlsv.listSinhVien:
            print("Danh sach sinh vien trong!")
        elif key == "2":
            id = int(input("Nhap ID: "))
            print("Cap nhat thanh cong!" if qlsv.updateSinhVien(id) else f"Sinh vien co ID = {id} khong ton tai.")
        elif key == "3":
            id = int(input("Nhap ID: "))
            print(f"Sinh vien co ID = {id} " + ("da bi xoa." if qlsv.deleteById(id) else "khong ton tai."))
        elif key == "4":
            qlsv.showSinhVien(qlsv.findByName(input("Nhap ten de tim kiem: ")))
        elif key in {"5", "6", "7"}:
            if key == "5":
                qlsv.sortByDiemTB()
            elif key == "6":
                qlsv.sortByMajor()
            qlsv.showSinhVien(qlsv.listSinhVien)
        else:
            print("Tuy chon khong hop le!")
    except ValueError as e:
        print("Gia tri khong hop le:", e)
