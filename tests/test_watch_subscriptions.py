from unittest.mock import patch

import pytest
import requests

from feedparser import http


@pytest.mark.parametrize(
    "path, expected",
    [
        ("research-watches?id=nasa-posts&channel=rss", "watches/nasa-posts?format=rss"),
        ("watch-card?id=us-software-jobs", "watches/us-software-jobs?format=rss"),
        (
            "research-watches?id=w-0123456789abcdef0123456789abcdef",
            "watches/w-0123456789abcdef0123456789abcdef?format=rss",
        ),
    ],
)
def test_watch_feed_http_request(path, expected):
    origin = "https://tools.tensorust.com/"
    response = requests.Response()
    response.url = origin + expected
    response.status_code = 200
    response.headers["ETag"] = '"sample"'
    response._content = b"<rss/>"
    result = {}
    with patch.object(http.requests, "get", return_value=response) as get:
        assert http.get(origin + path, result) == b"<rss/>"
    get.assert_called_once_with(
        origin + expected, headers={"Accept": http.ACCEPT_HEADER}, timeout=10
    )
    assert result["etag"] == '"sample"'
    assert result["href"] == origin + expected


@pytest.mark.parametrize(
    "url",
    [
        "https://tools.tensorust.com/watch-card?id=nasa-posts#grant=private",
        "https://tools.tensorust.com/research-watches?id=nasa-posts&days=7",
        "https://tools.tensorust.com/research-watches?id=w-123",
        "https://tools.tensorust.com.example.org/watch-card?id=nasa-posts",
        "https://example.org/blog/feed",
    ],
)
def test_other_inputs_keep_their_url(url):
    with patch.object(http.requests, "get", side_effect=requests.Timeout) as get:
        result = {}
        assert http.get(url, result) == b""
    assert get.call_args.args[0] == url
    assert result["bozo"]
