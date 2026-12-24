Fixed
-----

*   Resolve relative ``<enclosure>`` URLs in RSS feeds against the feed's
    base URI. Previously the enclosure URL stayed relative when
    ``xml:base`` was set, though entry links and Atom enclosures were
    resolved. (#636)
