import asyncio
from tornado.websocket import WebSocketClosedError, websocket_connect


async def main():
    try:
        connection = await websocket_connect("ws://localhost:8889/websocket/")
        while (message := input("Enter message ('exit' to quit): ")) != "exit":
            await connection.write_message(message)
            encrypted_message = await connection.read_message()
            if encrypted_message is None:
                raise WebSocketClosedError
            print("Encrypted message from server:", encrypted_message)
        connection.close()
    except (OSError, WebSocketClosedError):
        print("Cannot reach the server")


if __name__ == "__main__":
    asyncio.run(main())
