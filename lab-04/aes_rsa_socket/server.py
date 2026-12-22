import socket
import threading
from Crypto.Cipher import PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Random import get_random_bytes
from common import decrypt_message, encrypt_message, recv_frame, send_frame

server_key = RSA.generate(2048)

# Connected clients: socket -> AES key
clients = {}
clients_lock = threading.Lock()


def broadcast(sender, message):
    with clients_lock:
        for client, key in clients.items():
            if client is not sender:
                try:
                    send_frame(client, encrypt_message(key, message))
                except OSError:
                    pass  # that client's own thread removes it


def handle_client(client_socket, client_address):
    print(f"Connected with {client_address}")
    try:
        # Exchange RSA public keys, then send the AES key encrypted with the client's public key
        send_frame(client_socket, server_key.publickey().export_key())
        client_key = RSA.import_key(recv_frame(client_socket))
        aes_key = get_random_bytes(16)
        send_frame(client_socket, PKCS1_OAEP.new(client_key).encrypt(aes_key))
        with clients_lock:
            clients[client_socket] = aes_key

        message = None
        while message != "exit":
            message = decrypt_message(aes_key, recv_frame(client_socket))
            print(f"Received from {client_address}: {message}")
            broadcast(client_socket, message)
    except (OSError, ValueError) as e:
        print(f"Error with {client_address}: {e}")
    finally:
        with clients_lock:
            clients.pop(client_socket, None)
        client_socket.close()
        print(f"Connection with {client_address} closed")


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(("localhost", 12345))
    server_socket.listen(5)
    server_socket.settimeout(1)  # a blocking accept() ignores Ctrl+C on Windows
    while True:
        try:
            client_socket, client_address = server_socket.accept()
        except TimeoutError:
            continue
        threading.Thread(target=handle_client, args=(client_socket, client_address), daemon=True).start()


if __name__ == "__main__":
    main()
