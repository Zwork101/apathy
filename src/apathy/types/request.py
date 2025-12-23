
from pathlib import Path
from typing import Literal, Protocol

from multidict import CIMultiDictProxy


class Request(Protocol):

    @property
    def schema(self) -> str: ...

    @property
    def http_version(self) -> Literal["1.0", "1.1", "2.0"]: ...

    @property
    def method(self) -> str: ...

    @property
    def DELETE(self) -> bool: ...  # noqa: N802

    @property
    def GET(self) -> bool: ...  # noqa: N802

    @property
    def HEAD(self) -> bool: ...  # noqa: N802

    @property
    def OPTIONS(self) -> bool: ...  # noqa: N802

    @property
    def PATCH(self) -> bool: ...  # noqa: N802

    @property
    def POST(self) -> bool: ...  # noqa: N802

    @property
    def PUT(self) -> bool: ...  # noqa: N802

    @property
    def path(self) -> str: ...

    @property
    def raw_path(self) -> bytes | None: ...

    @property
    def headers(self) -> CIMultiDictProxy[str]: ...

    @property
    def client(self) -> tuple[str, int] | None: ...

    @property
    def server(self) -> tuple[str, int] | tuple[Path, None] | None: ...

    
