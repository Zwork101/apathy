from dataclasses import dataclass
from typing import override

from aiohttp.abc import AbstractView
from aiohttp.typedefs import Handler
from aiohttp.web import AbstractResource, AbstractRoute, AbstractRouteDef
from aiohttp.web_urldispatcher import (
    _ExpectHandler,  # pyright: ignore[reportPrivateUsage]
    _InfoDict,  # pyright: ignore[reportPrivateUsage]
)


class HXRoute(AbstractRoute):


    def __init__(
        self,
        method: str,
        handler: Handler | type[AbstractView],
        *,
        expect_handler: _ExpectHandler | None = None,
        resource: AbstractResource | None = None
    ) -> None:
        super().__init__(
            method,
            handler,
            expect_handler=expect_handler,
            resource=resource
        )

    @property
    @override
    def name(self) -> str | None:
        return self._name

    @override
    def get_info(self) -> _InfoDict:
        return {}
    
    @override
    def url_for(self, *args: str, **kwargs: str) -> URL:
        return super().url_for(*args, **kwargs)

class HXRouteDef(AbstractRouteDef):

    @override
    def register(self, router: UrlDispatcher) -> List[AbstractRoute]:
        return super().register(router)
