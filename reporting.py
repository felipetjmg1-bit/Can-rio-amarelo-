"""Safe HTML rendering helpers for BIM analysis reports."""

from html import escape


def escape_report_text(value: object) -> str:
    """Escape untrusted text before inserting it into an HTML text node."""
    return escape(str(value or ""))


def render_object_type_items(object_types: dict[object, int]) -> str:
    """Render escaped BIM type labels and integer counts as list items."""
    return "".join(
        f"<li>{escape_report_text(kind)}: "
        f"<strong>{int(count)}</strong> elementos</li>"
        for kind, count in object_types.items()
    )
