from collections import deque
from itertools import islice

from rolling.base import RollingObject
from rolling.structures.skiplist import IndexableSkiplist
from rolling.structures.sortedlist import SortedList


class Median(RollingObject):
    """
    Median value of a rolling window over a Python iterable.

    Parameters
    ----------

    iterable : any iterable object
    window_size : integer, the size of the rolling
        window moving over the iterable
    window_type : 'fixed' (default) or 'variable'
    tracker : 'sortedlist' (default) or 'skiplist'
        data structure used to track the order of the window values

    Complexity
    ----------

    For 'sortedlist' tracker:

        Update time:  O(k)
        Memory usage: O(k)

    For 'skiplist' tracker:

        Update time:  O(log k)
        Memory usage: O(k)

    where k is the size of the rolling window.

    Note that the 'sortedlist' tracker may be faster for smaller
    window sizes due to the overhead of skiplist operations.

    Notes
    -----

    The indexable skiplist to track the median uses an idea and
    code of R. Hettinger [1].

    [1] http://code.activestate.com/recipes/576930/

    """
    def __init__(
        self,
        iterable,
        window_size,
        window_type="fixed",
        tracker="sortedlist",
    ):

        self._buffer = deque()
        if tracker == "sortedlist":
            self._tracker = SortedList()
        elif tracker == "skiplist":
            self._tracker = IndexableSkiplist(window_size)
        else:
            raise ValueError(f"tracker must be one of 'skiplist' or 'sortedlist'")

        super().__init__(iterable, window_size, window_type)

    def _init_fixed(self):
        # update buffer and skiplist with initial values
        pass

    def _init_variable(self):
        # no further initialisation required for variable-size windows
        pass

    _init_indexed = _init_variable

    def _update_window(self, new):
        pass

    def _add_new(self, new):
        pass

    def _remove_old(self):
        pass

    @property
    def current_value(self):
        pass

    @property
    def _obs(self):
        pass

