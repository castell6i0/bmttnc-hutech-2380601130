import sys
from PyQt5.QtCore import QThread, pyqtSignal
from PyQt5.QtWidgets import QApplication, QLabel, QPlainTextEdit, QPushButton, QVBoxLayout, QWidget
from client import derive_shared_secret, generate_client_key_pair, load_server_public_key
from server import generate_dh_parameters, generate_server_key_pair, save_public_key


# Bài tập mở rộng câu 02: both sides of Bài thực hành 02 in one window.
class KeyGenerator(QThread):
    generated = pyqtSignal(object, object)

    def run(self):
        self.generated.emit(*generate_server_key_pair(generate_dh_parameters()))


class DHWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Diffie-Hellman Key Exchange")
        self.resize(640, 640)

        self.btn_server = QPushButton("1. Server: generate key pair")
        self.txt_public_key = QPlainTextEdit(readOnly=True)
        self.btn_client = QPushButton("2. Client: exchange keys", enabled=False)
        self.txt_server_secret = QPlainTextEdit(readOnly=True)
        self.txt_client_secret = QPlainTextEdit(readOnly=True)
        self.lbl_status = QLabel("Generate the server key pair first.")
        layout = QVBoxLayout(self)
        for widget in (
            self.btn_server, QLabel("server_public_key.pem"), self.txt_public_key,
            self.btn_client, QLabel("Shared secret (server)"), self.txt_server_secret,
            QLabel("Shared secret (client)"), self.txt_client_secret, self.lbl_status,
        ):
            layout.addWidget(widget)

        self.generator = KeyGenerator()
        self.generator.generated.connect(self.on_generated)
        self.btn_server.clicked.connect(self.generate)
        self.btn_client.clicked.connect(self.exchange)

    def generate(self):
        self.btn_server.setEnabled(False)
        self.btn_client.setEnabled(False)
        for box in (self.txt_public_key, self.txt_server_secret, self.txt_client_secret):
            box.clear()
        self.lbl_status.setText("Generating DH parameters, this can take a minute...")
        self.generator.start()

    def on_generated(self, private_key, public_key):
        self.btn_server.setEnabled(True)
        self.server_private_key = private_key
        try:
            save_public_key(public_key)
            with open("server_public_key.pem") as f:
                self.txt_public_key.setPlainText(f.read())
        except OSError as e:
            self.lbl_status.setText(f"Cannot save the public key: {e}")
            return
        self.btn_client.setEnabled(True)
        self.lbl_status.setText("Server public key saved.")

    def exchange(self):
        try:
            server_public_key = load_server_public_key()
            private_key, public_key = generate_client_key_pair(server_public_key.parameters())
            client_secret = derive_shared_secret(private_key, server_public_key)
            server_secret = derive_shared_secret(self.server_private_key, public_key)
        except (OSError, ValueError) as e:
            self.lbl_status.setText(f"Key exchange failed: {e}")
            return
        self.txt_server_secret.setPlainText(server_secret.hex())
        self.txt_client_secret.setPlainText(client_secret.hex())
        self.lbl_status.setText("Both secrets match." if server_secret == client_secret else "The secrets do NOT match.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DHWindow()
    window.show()
    exit_code = app.exec_()
    if window.generator.isRunning():
        window.generator.terminate()  # OpenSSL cannot be interrupted; nothing is written until it finishes
        window.generator.wait()
    sys.exit(exit_code)
