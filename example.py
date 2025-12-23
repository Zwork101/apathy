
from typing import Self

from apathy import path, root

@data


@path("/")
class Home:
    example: str

    @classmethod
    def pre(cls, r: str) -> Self:
        return cls(r)

    def 

