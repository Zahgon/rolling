from collections import deque
from itertools import islice

from rolling.base import RollingObject


class Any(RollingObject):
    """
    Iterator object that computes whether any values
    in a rolling window over a Python iterable
    evaluate to True.

    Parameters
    ----------

    iterable : any iterable object
    window_size : integer, the size of the rolling
        window moving over the iterable

    Complexity
    ----------

    Update time:  O(1)
    Memory usage: O(1)

    Examples
    --------

    >>> import rolling
    >>> seq = (1, 0, 0, 0, 6, 5)
    >>> r_any = rolling.Any(seq, 3)
    >>> next(r_any)
    True
    >>> next(r_any)
    False
    >>> r_any = rolling.Any(seq, 4)
    >>> list(r_any)
    [True, True, True]

    """

    def _init_fixed(self):
        pass

    def _init_variable(self):
        pass

    def _add_new(self, new):
        pass

    def _update_window(self, new):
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