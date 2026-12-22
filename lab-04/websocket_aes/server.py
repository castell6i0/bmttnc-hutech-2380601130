import asyncio
import tornado.web
import tornado.websocket
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad

# Bài tập mở rộng câu 04: the key stays on the server, clients only get iv + ciphertext as hex.
AES_KEY = get_random_bytes(16)


def encrypt_message(key, message):
    cipher = AES.new(key, AES.MODE_CBC)
    return (cipher.iv + cipher.encrypt(pad(message.encode(), AES.block_size))).hex()


class AESWebSocket(tornado.websocket.WebSocketHandler):
    def on_message(self, message):
        encrypted_message = encrypt_message(AES_KEY, message)
        print(f"Received: {message} -> Encrypted: {encrypted_message}")
        self.write_message(encrypted_message)


async def main():
    app = tornado.web.Application([(r"/websocket/", AESWebSocket)])
    app.listen(8889, "localhost")
    await asyncio.Event().wait()


if __name__ == "__main__":
    asyncio.run(main())
