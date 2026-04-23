from collections import defaultdict
from collections.abc import Mapping


class BiCounter(Mapping):
    """
    Bi-directional counter.

    Maps items to a count, and maps the counts to a set
    of items.

    Examples
    --------

    >>> bc = BiCounter()
    >>> bc.increment("a")
    >>> bc.increment("b")
    >>> bc.increment("c")
    >>> bc.increment("a")
    >>> bc.increment("b")
    >>> bc.get_most_common()
    {"a", "b"}
    >>> bc.decrement("b")
    >>> bc.get_most_common()
    {"a"}

    Parameters
    ----------

    iterable : optional iterable to initialise with

    """

    def __init__(self, iterable=None):
        self.item_to_freq = defaultdict(lambda: 0)
        self.freq_to_items = defaultdict(set)
        self.largest_count = 0
        if iterable is not None:
            for item in iterable:
                self.increment(item)

    def increment(self, item):
        pass

    def decrement(self, item):
        pass

    def get_most_common(self):
        """
        Return the item(s) with the highest frequency.

        """
        pass

    def __iter__(self):
        return iter(self.item_to_freq)

    def __len__(self):
        return len(self.item_to_freq)

    def __contains__(self, item):
        return item in self.item_to_freq

    def __getitem__(self, item):
        return self.item_to_freq[item]
