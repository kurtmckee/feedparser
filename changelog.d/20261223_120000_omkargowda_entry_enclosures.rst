Fixed
-----

*   Return an empty ``enclosures`` list for Atom and RSS entries that have no links,
    instead of raising an error. The ``links`` key of these entries is now an empty list. (#340)
