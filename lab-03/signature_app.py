import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from ui.signature import Ui_MainWindow
from client import call_api, show_info


# Bài tập mở rộng câu 02: RSA and ECC digital signatures on one screen (run lab-03/api.py first).
class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_gen_keys.clicked.connect(self.call_api_gen_keys)
        self.ui.btn_sign.clicked.connect(self.call_api_sign)
        self.ui.btn_verify.clicked.connect(self.call_api_verify)
        # A signature from one algorithm is meaningless for the other.
        self.ui.cb_algo.currentIndexChanged.connect(self.ui.txt_sign.clear)

    def route(self, action):
        return f"{self.ui.cb_algo.currentText().lower()}/{action}"

    def call_api_gen_keys(self):
        data = call_api(self, self.route("generate_keys"))
        if data:
            show_info(self, f"{self.ui.cb_algo.currentText()}: {data['message']}")

    def call_api_sign(self):
        data = call_api(self, self.route("sign"), {"message": self.ui.txt_info.toPlainText()})
        if data:
            self.ui.txt_sign.setText(data["signature"])
            show_info(self, "Signed Successfully")

    def call_api_verify(self):
        data = call_api(self, self.route("verify"), {"message": self.ui.txt_info.toPlainText(), "signature": self.ui.txt_sign.toPlainText()})
        if data:
            show_info(self, "Verified Successfully" if data["is_verified"] else "Verified Fail")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
