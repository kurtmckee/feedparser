import io
import json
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


@pytest.mark.parametrize("version", ["1", "1.1"])
@pytest.mark.parametrize("tags", [None, [], ["python", "中文", "<plain text>"]])
def test_json_tags(version, tags):
    item = {"id": "1", "content_text": "An entry"}
    if tags is not None:
        item["tags"] = tags
    document = {
        "version": "https://jsonfeed.org/version/" + version,
        "title": "Tagged feed",
        "items": [item],
    }
    result = feedparser.parse(io.StringIO(json.dumps(document)))
    assert not result.bozo
    entry = result.entries[0]
    if tags is None:
        assert "tags" not in entry
    else:
        assert entry.tags == [
            {"term": tag, "scheme": None, "label": None} for tag in tags
        ]
        assert all(isinstance(tag, feedparser.FeedParserDict) for tag in entry.tags)
    if tags:
        assert entry.category == tags[0]
    else:
        assert "category" not in entry
