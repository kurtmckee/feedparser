Fixed
-----

*   Do not let ``<itunes:summary>`` replace the summary that ``<description>``
    already provided. Previously an item with both tags reported the
    ``<itunes:summary>`` value as its summary, hiding the description. (#324)
