"""Author email detection must not backtrack quadratically.

A long author value with no ``@`` used to drive ``email_pattern.search()``
into quadratic backtracking, so a few hundred KB of attacker-controlled feed
content could tie up a worker for minutes. See issue #629.
"""

import time

import feedparser


def build_feed(managing_editor: str) -> str:
    return (
        '<?xml version="1.0"?><rss version="2.0"><channel><title>t</title>'
        f"<managingEditor>{managing_editor}</managingEditor>"
        "<item><title>i</title></item></channel></rss>"
    )


def test_long_author_value_without_email_parses_quickly():
    author = "a" * (128 * 1024)

    start = time.monotonic()
    parsed = feedparser.parse(build_feed(author))
    elapsed = time.monotonic() - start

    assert parsed.feed.author == author
    assert parsed.feed.get("author_detail", {}).get("email") is None
    # Linear scanning takes milliseconds; quadratic backtracking took ~1
    # minute for this input size.
    assert elapsed < 2.0


def test_author_email_is_still_detected():
    parsed = feedparser.parse(build_feed("joe@example.com (Joe Bloggs)"))

    assert parsed.feed.author_detail["name"] == "Joe Bloggs"
    assert parsed.feed.author_detail["email"] == "joe@example.com"


def test_author_email_after_long_name_is_still_detected():
    name = "a" * 4000
    parsed = feedparser.parse(build_feed(f"{name} joe@example.com"))

    assert parsed.feed.author_detail["email"] == "joe@example.com"
    assert parsed.feed.author_detail["name"] == name
