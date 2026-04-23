from collections import deque
from heapq import heapify, heappush, heappop
from itertools import islice
from operator import itemgetter

from .base import RollingObject

# A tuple in a window has a value and an index at which it will exit the window
_value = itemgetter(0)
_death = itemgetter(1)


class Min(RollingObject):
    """
    Iterator object that computes the minimum
    of a rolling window over a Python iterable.

    Parameters
    ----------

    iterable : any iterable object
    window_size : integer, the size of the rolling
        window moving over the iterable

    Complexity
    ----------

    Update time:  O(1)
    Memory usage: O(k)

    where k is the size of the rolling window

    Notes
    -----

    This method uses the algorithms outlined in [1] to
    maintain a deque of ascending minima.

    [1] http://www.richardhartersworld.com/cri/2001/slidingmin.html

    """

    # Note: _obs must be tracked separately, we cannot just use
    # the size of the buffer as the algorithm may overwrite existing
    # values with a new value, rather than appending the value

    def _init_fixed(self):
        pass

    def _init_variable(self):
        pass

    def _update_window(self, new):
        pass

    def _add_new(self, new):
        pass

    def _remove_old(self):
        pass

    @property
    def _obs(self):
        pass

    @property
    def current_value(self):
        pass

    def _init_indexed(self):
        raise NotImplementedError("window_type='indexed'")


class Max(RollingObject):
    """
    Iterator object that computes the maximum
    of a rolling window over a Python iterable.

    Parameters
    ----------

    iterable : any iterable object
    window_size : integer, the size of the rolling
        window moving over the iterable

    Complexity
    ----------

    Update time:  O(1)
    Memory usage: O(k)

    where k is the size of the rolling window

    Notes
    -----

    This method uses the algorithms outlined in [1] to
    maintain a deque of descending maxima.

    [1] http://www.richardhartersworld.com/cri/2001/slidingmin.html

    """

    # Note: _obs must be tracked separately, we cannot just use
    # the size of the buffer as the algorithm may overwrite existing
    # values with a new value, rather than appending the value

    def _init_fixed(self):
        pass

    def _init_variable(self):
        pass

    def _update_window(self, new):
        pass

    def _add_new(self, new):
        pass

    def _remove_old(self):
        pass

    @property
    def _obs(self):
        pass

    @property
    def current_value(self):
        pass

    def _init_indexed(self):
        raise NotImplementedError("window_type='indexed'")

class MinHeap(RollingObject):
    """
    Iterator object that computes the minimum value
    of a rolling window over a Python iterable.

    Parameters
    ----------

    iterable : any iterable object
    window_size : integer, the size of the rolling
        window moving over the iterable

    Complexity
    ----------

    Update time:  O(1)
    Memory usage: O(k) (if the iterable is unordered)

    where k is the size of the rolling window

    Notes
    -----

    This method uses a heap to keep track of the minimum
    values in the rolling window (as opposed to a deque
    used by the Min class).

    Items that expire are lazily deleted, which can mean
    that the heap can grow to be larger than the specified
    window size, k, in cases where data is ordered.
    """

    def _init_fixed(self):
        pass

    def _init_variable(self):
        pass

    def _update_window(self, new):
        pass

    def _add_new(self, new):
        pass

    def _remove_old(self):
        pass

    @property
    def _obs(self):
        pass

    @property
    def current_value(self):
        pass

    def _init_indexed(self):
        raise NotImplementedError("window_type='indexed'")