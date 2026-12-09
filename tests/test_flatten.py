from dataclasses import dataclass, field

from flatten import flatten_base


@dataclass
class FakeSpeckleObject:
    speckle_type: str
    elements: list["FakeSpeckleObject"] = field(default_factory=list)


def test_flattens_nested_elements_in_post_order():
    leaf = FakeSpeckleObject("Objects.Leaf")
    child = FakeSpeckleObject("Objects.Child", [leaf])
    root = FakeSpeckleObject("Objects.Root", [child])
    assert list(flatten_base(root)) == [leaf, child, root]


def test_supports_at_elements_fallback():
    child = FakeSpeckleObject("Objects.Child")
    root = FakeSpeckleObject("Objects.Root")
    del root.elements
    setattr(root, "@elements", [child])
    assert list(flatten_base(root)) == [child, root]


def test_ignores_none_children():
    root = FakeSpeckleObject("Objects.Root", [None])
    assert list(flatten_base(root)) == [root]


def test_prevents_infinite_recursion_on_cycles():
    first = FakeSpeckleObject("Objects.First")
    second = FakeSpeckleObject("Objects.Second")
    first.elements.append(second)
    second.elements.append(first)
    assert list(flatten_base(first)) == [second, first]
