Fixed
-----

*   Parse author information from JSON feeds that use the JSON Feed 1.1 ``authors`` list.

    Previously only the version 1 ``author`` object was read, so the feed-level
    and item-level ``authors``, ``author``, and ``author_detail`` values were
    missing for JSON Feed 1.1 documents. A version 1 ``author`` object now also
    populates the ``authors`` list.
