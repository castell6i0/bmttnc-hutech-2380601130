import socket
import threading
from Crypto.Cipher import PKCS1_OAEP
from Crypto.PublicKey import RSA
from common import decrypt_message, encrypt_message, recv_frame, send_frame


def connect():
    """Connect and exchange keys. Returns the socket and the AES key."""
    client_key = RSA.generate(2048)
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(("localhost", 12345))
    RSA.import_key(recv_frame(client_socket))  # server's public key
    send_frame(client_socket, client_key.publickey().export_key())
    return client_socket, PKCS1_OAEP.new(client_key).decrypt(recv_frame(client_socket))


def receive_messages(client_socket, aes_key):
    try:
        while True:
            print("Received:", decrypt_message(aes_key, recv_frame(client_socket)))
    except (OSError, ValueError):
        print("Disconnected")


def main():
    try:
        client_socket, aes_key = connect()
        receiver = threading.Thread(target=receive_messages, args=(client_socket, aes_key), daemon=True)
        receiver.start()

        message = None
        while message != "exit":
            message = input("Enter message ('exit' to quit): ")
            send_frame(client_socket, encrypt_message(aes_key, message))
        receiver.join()  # the server closes first, closing here could drop the unsent "exit"
    except OSError as e:
        print(f"Connection error: {e}")


if __name__ == "__main__":
    main()
