from functools import wraps
from typing import Callable, Any

from result_type import Result, T, E



def propagate(func) -> Callable[..., Result[T, E]]:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Result[T, E]:
        try:
            value = func(*args, **kwargs)
            if isinstance(value, Exception):
                return Result.Err(value)
            elif isinstance(value, type) and issubclass(value, Exception):
                return Result.Err(value())
            return Result.Ok(value)
        except Exception as e:
            return Result.Err(e)
    return wrapper
