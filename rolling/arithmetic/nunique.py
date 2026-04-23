from collections import Counter, deque
from itertools import islice

from rolling.base import RollingObject


class Nunique(RollingObject):
    """
    Iterator object that counts the number of
    unique values in a rolling window.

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

    Examples
    --------

    >>> import rolling
    >>> word = 'mississippi'
    >>> r_nunique = rolling.Nunique(word, 3)
    >>> next(r_nunique)
    3
    >>> next(r_nunique)
    2
    >>> r_nunique = rolling.Nunique(word, 4)
    >>> list(r_nunique)
    [3, 2, 2, 2, 2, 3, 3]

    """

    def _init_fixed(self):
        pass

    def _init_variable(self):
        pass

    _init_indexed = _init_variable

    def _update_window(self, new):
        # remove oldest value before appending new to buffer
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
