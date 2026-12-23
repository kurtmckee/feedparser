import pathlib

import pytest

import feedparser

from .helpers import fail_unless_eval, get_test_data

paths = list(pathlib.Path("tests/json").rglob("*.json"))


@pytest.mark.parametrize("path", paths)
def test_json(path):
    text = path.read_text()
    description, eval_string, skip_unless = get_test_data(str(path), text)
    fail_unless_eval(str(path), eval_string)


def test_attachments_are_exposed_as_enclosures():
    data = pathlib.Path("tests/json/example.json").read_bytes()
    first, second = feedparser.parse(data).entries
    assert first.enclosures == [
        {
            "href": "https://example.org/second-item-show.mp4",
            "type": "video/mp4",
            "length": 12000000,
        }
    ]
    assert first["enclosures"] == first.enclosures
    assert first.links[0].rel == "enclosure"
    assert second.enclosures == []
