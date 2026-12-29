from typing import (
    Any, Callable, Iterable, Optional, Protocol, Sequence, TypeVar, overload,
)

__all__ = [
    'nondeterministic', 'guess', 'GuessError',
    'success', 'majority', 'maximize', 'minimize'
]

_T = TypeVar('_T')
_F = TypeVar('_F', bound=Callable[..., Any])

class GuessError(RuntimeError): ...

def nondeterministic(function: _F) -> _F: ...

# A mode combines branch results, which need not have the type of a choice.
@overload
def guess(choices: Iterable[bool] = ..., mode: Callable[..., Any] = ...) -> bool: ...
@overload
def guess(choices: Iterable[_T], mode: Callable[..., Any] = ...) -> _T: ...

def success(lst: Sequence[_T]) -> Optional[_T]: ...
def majority(lst: Sequence[Any]) -> bool: ...

class _Optimiser(Protocol):
    def __call__(self, lst: Iterable[Optional[_T]]) -> Optional[_T]: ...

def maximize(key: Callable[[Any], Any] = ...) -> _Optimiser: ...
def minimize(key: Callable[[Any], Any] = ...) -> _Optimiser: ...
