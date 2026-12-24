import feedparser.sanitizer


def test_style_attr_is_enabled():
    html = """<p style="margin: 15em;">example</p>"""
    result = feedparser.sanitizer.sanitize_html(html, None, "text/html")
    assert result == html


def test_style_attr_can_be_disabled():
    html = """<p style="margin: 15em;">example</p>"""
    expected = """<p>example</p>"""
    original_attrs = feedparser.sanitizer.HTMLSanitizer.acceptable_attributes
    feedparser.sanitizer.HTMLSanitizer.acceptable_attributes = set()
    result = feedparser.sanitizer.sanitize_html(html, None, "text/html")
    feedparser.sanitizer.HTMLSanitizer.acceptable_attributes = original_attrs
    assert result == expected


def test_data_attributes_are_preserved():
    html = '<p data-value="1" data-my-attr="a">example</p>'
    # Attributes are sorted during normalization.
    expected = '<p data-my-attr="a" data-value="1">example</p>'
    result = feedparser.sanitizer.sanitize_html(html, None, "text/html")
    assert result == expected


def test_data_attribute_names_are_lowercased():
    html = '<p DATA-VALUE="1">example</p>'
    expected = '<p data-value="1">example</p>'
    result = feedparser.sanitizer.sanitize_html(html, None, "text/html")
    assert result == expected


def test_invalid_data_attributes_are_stripped():
    # ``data-`` with no suffix is not a valid data attribute, and event
    # handlers must still be removed.
    html = '<p data-="empty" onclick="evil()">example</p>'
    expected = "<p>example</p>"
    result = feedparser.sanitizer.sanitize_html(html, None, "text/html")
    assert result == expected
