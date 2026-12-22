import socket
from common import decrypt_message, encrypt_message, recv_frame, send_frame

# Run: python test_common.py
key = bytes(16)
a, b = socket.socketpair()
messages = ["xin chào", "", "x" * 5000]
for message in messages:
    send_frame(a, encrypt_message(key, message))
assert [decrypt_message(key, recv_frame(b)) for _ in messages] == messages
a.close()
try:
    recv_frame(b)
    raise AssertionError("a closed connection must raise")
except ConnectionError:
    print("OK")
