from collections import Counter, deque
from itertools import islice

from rolling.base import RollingObject


class Product(RollingObject):
    """
    Iterator object that computes the product of a
    rolling window over a Python iterable.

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
    >>> seq = (8, 1, 1, 3, 6, 5)
    >>> r_prod = rolling.Product(seq, 3)
    >>> next(r_prod)
    8
    >>> next(r_prod)
    3
    >>> r_prod = rolling.Product(seq, 4)
    >>> list(r_prod)
    [24, 18, 90]

    """

    def _init_fixed(self):
        pass

    def _init_variable(self):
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
