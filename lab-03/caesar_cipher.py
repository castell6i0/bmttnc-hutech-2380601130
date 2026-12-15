import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from ui.caesar import Ui_MainWindow
from client import call_api, show_info


# Calls the Caesar API of lab-02 (run lab-02/api.py first).
class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)

    def call_api_encrypt(self):
        data = call_api(self, "caesar/encrypt", {
            "plain_text": self.ui.txt_plain_text.toPlainText(),
            "key": self.ui.txt_key.text(),
        })
        if data:
            self.ui.txt_cipher_text.setText(data["encrypted_message"])
            show_info(self, "Encrypted Successfully")

    def call_api_decrypt(self):
        data = call_api(self, "caesar/decrypt", {
            "cipher_text": self.ui.txt_cipher_text.toPlainText(),
            "key": self.ui.txt_key.text(),
        })
        if data:
            self.ui.txt_plain_text.setText(data["decrypted_message"])
            show_info(self, "Decrypted Successfully")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
