from collections.abc import Callable
from dataclasses import dataclass
from typing import Protocol, Self


class PathController(Protocol):

    @classmethod
    def pre(cls, r: str) -> Self: ...


def path(path: str) -> Callable[[type[PathController]], type[PathController]]:
    def cls_wrapper(controller: type[PathController]) -> type[PathController]:
        return dataclass(controller)
    return cls_wrapper
