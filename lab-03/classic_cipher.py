import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from ui.classic import Ui_MainWindow
from client import call_api, show_info

# Bài tập mở rộng câu 01: calls the lab-02 API (run lab-02/api.py first). Combo box text -> API route.
ROUTES = {"Vigenere": "vigenere", "Rail Fence": "railfence", "Playfair": "playfair", "Transposition": "transposition"}


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)

    def route(self, action):
        return f"{ROUTES[self.ui.cb_cipher.currentText()]}/{action}"

    def call_api_encrypt(self):
        data = call_api(self, self.route("encrypt"), {
            "plain_text": self.ui.txt_plain_text.toPlainText(),
            "key": self.ui.txt_key.text(),
        })
        if data:
            self.ui.txt_cipher_text.setText(data["encrypted_text"])
            show_info(self, "Encrypted Successfully")

    def call_api_decrypt(self):
        data = call_api(self, self.route("decrypt"), {
            "cipher_text": self.ui.txt_cipher_text.toPlainText(),
            "key": self.ui.txt_key.text(),
        })
        if data:
            self.ui.txt_plain_text.setText(data["decrypted_text"])
            show_info(self, "Decrypted Successfully")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
