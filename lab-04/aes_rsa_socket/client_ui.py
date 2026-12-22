import socket
import sys
from PyQt5.QtCore import QThread, pyqtSignal
from PyQt5.QtWidgets import QApplication, QHBoxLayout, QLineEdit, QPlainTextEdit, QPushButton, QVBoxLayout, QWidget
from client import connect
from common import decrypt_message, encrypt_message, recv_frame, send_frame


# Bài tập mở rộng câu 01: chat window for Bài thực hành 01 (run server.py first).
class Receiver(QThread):
    connected = pyqtSignal()
    received = pyqtSignal(str)
    disconnected = pyqtSignal(str)
    client_socket = None

    def run(self):
        try:
            self.client_socket, self.aes_key = connect()
            self.connected.emit()
            while not self.isInterruptionRequested():
                self.received.emit(decrypt_message(self.aes_key, recv_frame(self.client_socket)))
        except (OSError, ValueError) as e:
            self.disconnected.emit(str(e))


class ChatWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AES-RSA Socket Chat")
        self.resize(480, 400)

        self.txt_chat = QPlainTextEdit(readOnly=True)
        self.txt_message = QLineEdit(placeholderText="Enter message", maxLength=10000)
        self.btn_connect = QPushButton("Connect")
        self.btn_send = QPushButton("Send")
        row = QHBoxLayout()
        row.addWidget(self.txt_message)
        row.addWidget(self.btn_send)
        layout = QVBoxLayout(self)
        layout.addWidget(self.btn_connect)
        layout.addWidget(self.txt_chat)
        layout.addLayout(row)

        self.receiver = Receiver()
        self.receiver.connected.connect(self.on_connected)
        self.receiver.received.connect(lambda message: self.txt_chat.appendPlainText(f"Received: {message}"))
        self.receiver.disconnected.connect(self.on_disconnected)
        self.btn_connect.clicked.connect(self.start)
        self.btn_send.clicked.connect(self.send)
        self.txt_message.returnPressed.connect(self.send)
        self.start()

    def set_online(self, online):
        self.txt_message.setEnabled(online)
        self.btn_send.setEnabled(online)

    def start(self):
        self.set_online(False)
        self.btn_connect.setEnabled(False)
        self.txt_chat.appendPlainText("Connecting...")
        self.receiver.start()

    def on_connected(self):
        self.txt_chat.appendPlainText("Connected")
        self.set_online(True)
        self.txt_message.setFocus()

    def on_disconnected(self, reason):
        self.receiver.wait()
        self.txt_chat.appendPlainText(f"Disconnected: {reason}")
        self.set_online(False)
        self.btn_connect.setEnabled(True)

    def send(self):
        message = self.txt_message.text()
        if not message:
            return
        try:
            send_frame(self.receiver.client_socket, encrypt_message(self.receiver.aes_key, message))
        except OSError:
            return  # the receiver thread reports the disconnection; keep the text
        self.txt_chat.appendPlainText(f"You: {message}")
        self.txt_message.clear()

    def closeEvent(self, event):
        self.receiver.requestInterruption()
        if self.receiver.client_socket:
            try:
                self.receiver.client_socket.shutdown(socket.SHUT_RDWR)  # wakes the receiver thread
            except OSError:
                pass
        self.receiver.wait()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ChatWindow()
    window.show()
    sys.exit(app.exec_())
