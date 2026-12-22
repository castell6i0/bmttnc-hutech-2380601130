import socket
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

MAX_FRAME = 1024 * 1024


# shortcut: CBC has no integrity check and RSA keys are not authenticated, use AES-GCM and certificates outside the lab.
def encrypt_message(key, message):
    cipher = AES.new(key, AES.MODE_CBC)
    return cipher.iv + cipher.encrypt(pad(message.encode(), AES.block_size))


def decrypt_message(key, encrypted_message):
    iv = encrypted_message[:AES.block_size]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    return unpad(cipher.decrypt(encrypted_message[AES.block_size:]), AES.block_size).decode()


# TCP is a byte stream: prefix each message with its length so messages never merge or split.
def send_frame(sock, data):
    sock.sendall(len(data).to_bytes(4, "big") + data)


def recv_frame(sock):
    length = int.from_bytes(recv_exact(sock, 4), "big")
    if length > MAX_FRAME:
        raise ConnectionError("Frame too large")
    return recv_exact(sock, length)


def recv_exact(sock, size):
    data = sock.recv(size, socket.MSG_WAITALL)
    if len(data) < size:
        raise ConnectionError("Connection closed")
    return data
