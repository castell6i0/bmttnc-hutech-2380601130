import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from ui.rsa import Ui_MainWindow
from client import call_api, show_info


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_gen_keys.clicked.connect(self.call_api_gen_keys)
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)
        self.ui.btn_sign.clicked.connect(self.call_api_sign)
        self.ui.btn_verify.clicked.connect(self.call_api_verify)

    def call_api_gen_keys(self):
        data = call_api(self, "rsa/generate_keys")
        if data:
            show_info(self, data["message"])

    def call_api_encrypt(self):
        data = call_api(self, "rsa/encrypt", {"message": self.ui.txt_plain_text.toPlainText(), "key_type": "public"})
        if data:
            self.ui.txt_cipher_text.setText(data["encrypted_message"])
            show_info(self, "Encrypted Successfully")

    def call_api_decrypt(self):
        data = call_api(self, "rsa/decrypt", {"ciphertext": self.ui.txt_cipher_text.toPlainText(), "key_type": "private"})
        if data:
            self.ui.txt_plain_text.setText(data["decrypted_message"])
            show_info(self, "Decrypted Successfully")

    def call_api_sign(self):
        data = call_api(self, "rsa/sign", {"message": self.ui.txt_info.toPlainText()})
        if data:
            self.ui.txt_sign.setText(data["signature"])
            show_info(self, "Signed Successfully")

    def call_api_verify(self):
        data = call_api(self, "rsa/verify", {"message": self.ui.txt_info.toPlainText(), "signature": self.ui.txt_sign.toPlainText()})
        if data:
            show_info(self, "Verified Successfully" if data["is_verified"] else "Verified Fail")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
