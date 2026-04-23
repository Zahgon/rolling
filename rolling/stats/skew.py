from collections import deque
from itertools import islice
from math import sqrt

from rolling.base import RollingObject


class Skew(RollingObject):
    """
    Iterator object that computes the skewness
    of a rolling window over a Python iterable.

    Parameters
    ----------

    iterable : any iterable object
    window_size : integer, the size of the rolling
        window moving over the iterable (must be
        greater than 2)

    Complexity
    ----------

    Update time:  O(1)
    Memory usage: O(k)

    where k is the size of the rolling window

    Notes
    -----

    This implementation of rolling skewness is based
    on the pandas code here:

    https://github.com/pandas-dev/pandas/blob/master/pandas/_libs/window.pyx

    """

    def _init_fixed(self):
        pass

    def _init_variable(self):
        pass

    def _init_indexed(self):
        pass

    def _add_new(self, new):
        pass

    def _remove_old(self):
        pass

    def _update_window(self, new):
        pass

    @property
    def current_value(self):
        pass

    @property
    def _obs(self):
        pass
