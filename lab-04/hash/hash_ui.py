import hashlib
import sys
from PyQt5.QtWidgets import QApplication, QComboBox, QFormLayout, QPlainTextEdit, QWidget
from md5_hash import md5

ALGORITHMS = {
    "MD5 (no library)": md5,
    "MD5": lambda data: hashlib.md5(data).hexdigest(),
    "SHA-256": lambda data: hashlib.sha256(data).hexdigest(),
    "SHA-3": lambda data: hashlib.sha3_256(data).hexdigest(),
    "BLAKE2": lambda data: hashlib.blake2b(data).hexdigest(),
}


# Bài tập mở rộng câu 03: the hash is updated while typing.
class HashWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hash Functions")
        self.resize(560, 320)
        self.cb_algorithm = QComboBox()
        self.cb_algorithm.addItems(ALGORITHMS)
        self.txt_input = QPlainTextEdit()
        self.txt_hash = QPlainTextEdit(readOnly=True)
        layout = QFormLayout(self)
        layout.addRow("Algorithm:", self.cb_algorithm)
        layout.addRow("Text:", self.txt_input)
        layout.addRow("Hash:", self.txt_hash)
        self.cb_algorithm.currentIndexChanged.connect(self.update_hash)
        self.txt_input.textChanged.connect(self.update_hash)
        self.update_hash()

    def update_hash(self):
        data = self.txt_input.toPlainText().encode("utf-8")
        self.txt_hash.setPlainText(ALGORITHMS[self.cb_algorithm.currentText()](data))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HashWindow()
    window.show()
    sys.exit(app.exec_())
