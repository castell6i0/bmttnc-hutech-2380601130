import asyncio
from tornado.httpclient import HTTPClientError
from tornado.websocket import websocket_connect


async def main():
    while True:
        print("Reading...")
        try:
            connection = await websocket_connect("ws://localhost:8888/websocket/", ping_interval=10)
            while (message := await connection.read_message()) is not None:
                print(f"Received word from server: {message}")
            print("Disconnected, reconnecting in 3 seconds...")
        except (OSError, HTTPClientError):
            print("Could not connect, retrying in 3 seconds...")
        await asyncio.sleep(3)


if __name__ == "__main__":
    asyncio.run(main())
