import asyncio
import random
import tornado.web
import tornado.websocket

FRUITS = ["apple", "banana", "orange", "grape", "melon"]


class WebSocketServer(tornado.websocket.WebSocketHandler):
    clients = set()

    def open(self):
        self.clients.add(self)

    def on_close(self):
        self.clients.discard(self)

    @classmethod
    def send_message(cls, message):
        print(f"Sending message {message} to {len(cls.clients)} client(s).")
        for client in list(cls.clients):
            try:
                client.write_message(message)
            except tornado.websocket.WebSocketClosedError:
                pass  # on_close is about to remove it


async def main():
    app = tornado.web.Application([(r"/websocket/", WebSocketServer)], websocket_ping_interval=10)
    app.listen(8888)
    while True:
        await asyncio.sleep(3)
        WebSocketServer.send_message(random.choice(FRUITS))


if __name__ == "__main__":
    asyncio.run(main())
