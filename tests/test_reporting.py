from reporting import escape_report_text, render_object_type_items


def test_escape_report_text_blocks_markup_injection():
    assert escape_report_text("<script>alert(1)</script>") == (
        "&lt;script&gt;alert(1)&lt;/script&gt;"
    )


def test_render_object_types_escapes_labels_and_formats_counts():
    rendered = render_object_type_items({"<img src=x onerror=alert(1)>": 3})
    assert "<img" not in rendered
    assert "&lt;img" in rendered
    assert "<strong>3</strong>" in rendered
