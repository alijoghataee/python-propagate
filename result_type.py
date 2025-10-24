from dataclasses import dataclass
from typing import Callable, Union

from typing import TypeVar, Generic, Optional, ParamSpec

T = TypeVar("T")
E = TypeVar("E", bound=Exception)
P = ParamSpec("P")
SIMPLE_TYPE = Union[str, int, float, bool, list, dict, tuple, set]

@dataclass
class Result(Generic[T, E]):
    __ok: Optional[T] = None
    __err: Optional[E] = None

    @staticmethod
    def create(ok: Optional[T] = None, err: Optional[E] = None) -> "Result[T, E]":
        assert (ok is None) != (err is None), "Only one of ok or err must be provided"
        if ok:
            result = Result()
            result.__ok = ok
            return result
        else:
            result = Result()
            result.__err = err
            return result

    @property
    def is_ok(self) -> bool:
        return self.__ok is not None

    @property
    def is_err(self) -> bool:
        return self.__err is not None

    @staticmethod
    def Ok(value: T) -> "Result[T, E]":
        return Result.create(ok=value)

    @staticmethod
    def Err(error: E) -> "Result[T, E]":
        return Result.create(err=error)

    def unwrap(self) -> T:
        if self.is_ok:
            return self.__ok
        raise self.__err

    def exception(self, message: str) -> T:
        if self.is_ok:
            return self.__ok
        err = self.__err
        raise type(err)(f"{message}")

    def unwrap_or(self, value: SIMPLE_TYPE) -> T | SIMPLE_TYPE:
        assert type(value) is type(self)
        if self.is_ok:
            return self.__ok
        return value

    def unwrap_or_else(self, fallback: Callable[[E], T]) -> T | Callable:
        if self.is_ok:
            return self.__ok
        return fallback(self.__err)