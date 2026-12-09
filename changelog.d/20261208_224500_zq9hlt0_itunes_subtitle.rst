Fixed
-----

*   Keep the channel ``<description>`` when a feed also contains
    ``<itunes:subtitle>``. Previously whichever element appeared last
    replaced the other, so ``feed.description`` could return the subtitle. (#34)
