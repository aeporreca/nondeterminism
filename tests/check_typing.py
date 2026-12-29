"""Run mypy --strict on this file to check the public API."""

from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from typing_extensions import assert_type

    from nondeterminism import (
        guess, majority, maximize, minimize, nondeterministic, success,
    )

    @nondeterministic
    def choose(start: int) -> int:
        return guess(range(start), mode=maximize)

    assert_type(choose(start=3), int)
    assert_type(guess(), bool)
    assert_type(guess(mode=majority), bool)
    assert_type(guess(['one', 'two'], mode=maximize(len)), str)
    assert_type(success([1, 2]), Optional[int])
    assert_type(majority([True, False]), bool)
    assert_type(minimize()([1, None, 2]), Optional[int])
