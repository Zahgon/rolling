from collections import deque
from itertools import islice

from .base_pairwise import RollingPairwise


class ApplyPairwise(RollingPairwise):
    """
    Apply a binary function to windows over two iterables.

    Parameters
    ----------

    iterable : any iterable object
    window_size : integer, the size of the rolling
        window moving over the iterable
    function : callable,
        a binary callable to be applied to the current
        window of each iterable

    Complexity
    ----------

    Update time:  function dependent
    Memory usage: O(k)

    where k is the size of the rolling window

    Example
    --------

    >>> from rolling import ApplyPairwise
    >>> from statistics import correlation
    >>> seq_1 = [1, 2, 3, 4, 5]
    >>> seq_2 = [1, 2, 3, 2, 1]
    >>> r_corr = ApplyPairwise(seq_1, seq_2, window_size=3, function=correlation)
    >>> list(r_corr)
    [1.0, 0.0, -1.0]

    """
    def __init__(self, iterable_1, iterable_2, window_size, function, window_type="fixed"):
        self._buffer_1 = deque(maxlen=window_size)
        self._buffer_2 = deque(maxlen=window_size)
        self._function = function
        super().__init__(iterable_1, iterable_2, window_size=window_size, window_type=window_type)

    def _init_fixed(self):
        pass

    def _init_variable(self):
        pass # no action required

    @property
    def current_value(self):
        pass

    def _add_new(self, new_1, new_2):
        pass

    def _remove_old(self):
        pass

    def _update_window(self, new_1, new_2):
        pass

    @property
    def _obs(self):
        pass

    def __repr__(self):
        return "RollingPairwise(operation='{}', window_size={}, window_type='{}')".format(
            self._function.__name__, self.window_size, self.window_type
        )
