"""Utilities for flattening nested Speckle Base objects."""

from collections.abc import Iterable, Iterator

from specklepy.objects import Base


def flatten_base(base: Base) -> Iterator[Base]:
    """Yield a Speckle object tree in post-order, without revisiting cycles.

    Args:
        base: Root Speckle object.

    Yields:
        Each distinct Base object found in the nested elements tree.
    """
    visited: set[int] = set()

    def walk(current: Base) -> Iterator[Base]:
        if current is None:
            return
        identity = id(current)
        if identity in visited:
            return
        visited.add(identity)

        children = getattr(current, "elements", None)
        if children is None:
            children = getattr(current, "@elements", None)

        if isinstance(children, Iterable) and not isinstance(
            children, (str, bytes, bytearray)
        ):
            for child in children:
                if child is not None:
                    yield from walk(child)
        yield current

    yield from walk(base)
