from itertools import count

from SinhVien import SinhVien


class QuanLySinhVien:
    def __init__(self):
        self.listSinhVien = []
        self._ids = count(1)  # ID tự tăng, không dùng lại ID của sinh viên đã xóa

    def nhapThongTin(self):
        name = input("Nhap ten sinh vien: ")
        sex = input("Nhap gioi tinh sinh vien: ")
        major = input("Nhap chuyen nganh cua sinh vien: ")
        diemTB = float(input("Nhap diem trung binh (he 10): "))
        if not 0 <= diemTB <= 10:
            raise ValueError("diem phai tu 0 den 10")
        return name, sex, major, diemTB

    def themSinhVien(self):
        thongTin = self.nhapThongTin()
        self.listSinhVien.append(SinhVien(next(self._ids), *thongTin))

    def findByID(self, id):
        return next((sv for sv in self.listSinhVien if sv.id == id), None)

    def updateSinhVien(self, id):
        sv = self.findByID(id)
        if sv:
            sv.name, sv.sex, sv.major, sv.diemTB = self.nhapThongTin()
        return sv is not None

    def deleteById(self, id):
        sv = self.findByID(id)
        if sv:
            self.listSinhVien.remove(sv)
        return sv is not None

    def findByName(self, keyword):
        return [sv for sv in self.listSinhVien if keyword.lower() in sv.name.lower()]

    def sortByDiemTB(self):
        self.listSinhVien.sort(key=lambda sv: sv.diemTB)

    def sortByMajor(self):
        self.listSinhVien.sort(key=lambda sv: sv.major.lower())

    def showSinhVien(self, listSV):
        print(f"{'ID':<6}{'Name':<20}{'Sex':<8}{'Major':<16}{'Diem TB':<10}Hoc luc")
        for sv in listSV:
            print(f"{sv.id:<6}{sv.name:<20}{sv.sex:<8}{sv.major:<16}{sv.diemTB:<10}{sv.hocLuc}")
