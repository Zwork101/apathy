from collections.abc import Callable
from dataclasses import dataclass
from typing import dataclass_transform

from .controllers import path


@dataclass_transform(kw_only_default=True)
def partial_of[T](a: type) -> Callable[[type[T]], type[T]]:
    def datacls(t: type[T]) -> type[T]:
        return dataclass(kw_only=True, slots=True)(t)
    return datacls


__all__ = (
    "partial_of",
    "path",
)
