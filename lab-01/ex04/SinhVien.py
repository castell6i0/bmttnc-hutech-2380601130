class SinhVien:
    def __init__(self, id, name, sex, major, diemTB):
        self.id = id
        self.name = name
        self.sex = sex
        self.major = major
        self.diemTB = diemTB

    @property
    def hocLuc(self):
        # Tính từ diemTB nên luôn đúng sau khi cập nhật điểm
        if self.diemTB >= 8:
            return "Gioi"
        if self.diemTB >= 6.5:
            return "Kha"
        if self.diemTB >= 5:
            return "Trung binh"
        return "Yeu"
