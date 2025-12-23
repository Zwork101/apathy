from collections.abc import Callable, Coroutine, Iterable
from typing import Any, Literal, NotRequired, Protocol, TypedDict


class ScopeAsgi(TypedDict):
    version: str
    spec_version: NotRequired[str]


class Scope(TypedDict):
    asgi: ScopeAsgi


class HTTPScope(Scope):
    type: Literal["http"]
    http_version: Literal["1.0", "1.1", "2.0"]
    method: str
    scheme: NotRequired[str]
    path: str
    raw_path: NotRequired[bytes]
    query_string: bytes
    root_path: str
    headers: Iterable[tuple[bytes, bytes]]
    client: tuple[str, int] | None
    server: tuple[str, int | None] | None
    state: NotRequired[tuple[str, Any]]  # pyright: ignore[reportExplicitAny]


class HTTPReceive(TypedDict):
    type: Literal["http.request"]
    body: NotRequired[bytes]
    more_body: NotRequired[bool]


class HTTPResponseStart(TypedDict):
    type: Literal["http.response.start"]
    status: int
    headers: Iterable[tuple[bytes, bytes]]
    trailers: bool


class HTTPResponseBody(TypedDict):
    type: Literal["http.response.body"]
    body: NotRequired[bytes]
    more_body: NotRequired[bool]


class HTTPDisconnect(TypedDict):
    type: Literal["http.disconnect"]


class WebsocketScope(Scope):
    type: Literal["websocket"]
    http_version: Literal["1.1", "2.0"]
    method: str
    scheme: NotRequired[str]
    path: str
    raw_path: NotRequired[bytes]
    query_string: bytes
    root_path: str
    headers: Iterable[tuple[bytes, bytes]]
    client: tuple[str, int]
    server: tuple[str, int | None]
    subprotocols: NotRequired[Iterable[str]]
    state: NotRequired[tuple[str, Any]]  # pyright: ignore[reportExplicitAny]


class WebsocketConnect(TypedDict):
    type: Literal["websocket.connect"]


class WebsocketAccept(TypedDict):
    type: Literal["websocket.accept"]
    subprotocol: NotRequired[str]
    headers: NotRequired[Iterable[tuple[bytes, bytes]]]


class HasBytes(TypedDict):
    bytes: bytes
    text: NotRequired[str | None]


class HasText(TypedDict):
    bytes: NotRequired[bytes | None]
    text: str


class WebsocketReceiveBytes(HasBytes):
    type: Literal["websocket.receive"]


class WebsocketReceiveText(HasText):
    type: Literal["websocket.receive"]


class WebsocketSendBytes(HasBytes):
    type: Literal["websocket.send"]


class WebsocketSendText(HasText):
    type: Literal["websocket.send"]


class WebsocketDisconnect(TypedDict):
    type: Literal["websocket.disconnect"]
    code: int
    reason: NotRequired[str]


class WebsocketClose(TypedDict):
    type: Literal["websocket.close"]
    code: NotRequired[int]
    reason: NotRequired[str]


WebScope = HTTPScope | WebsocketScope
IncomingMessageHTTP = HTTPReceive | HTTPDisconnect
IncomingMessageWebsocket = \
    WebsocketReceiveText | WebsocketReceiveText | WebsocketDisconnect
IncomingMessage = IncomingMessageHTTP | IncomingMessageWebsocket

HTTPReceiver = Callable[[], Coroutine[None, None, IncomingMessageHTTP]]
WebsocketReceiver = Callable[[], Coroutine[None, None, IncomingMessageWebsocket]]

OutgoingMessageHTTP = HTTPResponseStart | HTTPResponseBody
OutgoingMessageWebsocket = WebsocketAccept | WebsocketSendBytes \
    | WebsocketSendText | WebsocketClose
OutgoingMessage = OutgoingMessageHTTP | OutgoingMessageWebsocket

HTTPSender = Callable[[OutgoingMessageHTTP], Coroutine[None, None, None]]
WebsocketSender = Callable[[OutgoingMessageWebsocket], Coroutine[None, None, None]]

Receiver = Callable[[], Coroutine[None, None, IncomingMessage]]
Sender = Callable[[OutgoingMessage], Coroutine[None, None, None]]

class ASGIApplication(Protocol):

    async def __call__(
        self,
        scope: HTTPScope | WebsocketScope,
        receive: Receiver,
        send: Sender
    ) -> None: ...
