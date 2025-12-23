from typing import override

from apathy.errors import ProtocolError
from apathy.types.asgi import (
    ASGIApplication,
    HTTPReceiver,
    HTTPScope,
    HTTPSender,
    Receiver,
    Sender,
    WebsocketReceiver,
    WebsocketScope,
    WebsocketSender,
)


class Appathy(ASGIApplication):

    async def _handle_http(
        self,
        scope: HTTPScope,
        receive: HTTPReceiver,
        send: HTTPSender
    ) -> None: ...

    async def _handle_websocket(
        self,
        scope: WebsocketScope,
        receive: WebsocketReceiver,
        send: WebsocketSender
    ) -> None: ...


    @override
    async def __call__(
        self,
        scope: HTTPScope | WebsocketScope,
        receive: Receiver,
        send: Sender
    ) -> None:
        print(scope)
        if scope["type"] == "http":
            await self._handle_http(scope, receive, send)  # pyright: ignore[reportArgumentType]
        elif scope["type"] == "websocket":
            await self._handle_websocket(scope, receive, send)  # pyright: ignore[reportArgumentType]
        else:
            msg = f"Unknown Protocol Type: {scope["type"]}"
            raise ProtocolError(msg)


app = Appathy()
