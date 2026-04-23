from collections import deque
from itertools import islice
from math import sqrt

from rolling.base import RollingObject


class Var(RollingObject):
    """
    Iterator object that computes the variance
    of a rolling window over a Python iterable.

    Parameters
    ----------

    iterable : any iterable object
    window_size : integer, the size of the rolling
        window moving over the iterable
    ddof : int, default 1, the divisor used in calculation
        is (N - ddof) where N is the number of observations

    Complexity
    ----------

    Update time:  O(1)
    Memory usage: O(k)

    where k is the size of the rolling window

    Notes
    -----

    Welford's algorithm is used to compute the variance.

    Note that ddof must be less than window_size, otherwise
    a value error is raised during initialisation.

    Otherwise, if (N - ddof) is less than 0 (for variable-size
    windows), the variance is computed as NaN.

    """
    def __init__(self, iterable, window_size, window_type="fixed", ddof=1):
        self.ddof = ddof
        self._mean = 0.0  # mean of values
        self._sslm = 0.0  # sum of squared values less the mean
        super().__init__(iterable, window_size, window_type)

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


class Std(Var):
    """
    Iterator object that computes the standard deviation
    of a rolling window over a Python iterable.

    Parameters
    ----------

    iterable : any iterable object
    window_size : integer, the size of the rolling
        window moving over the iterable
    ddof : int, default 1, the divisor used in calculation
        is (N - ddof) where N is the number of observations

    Complexity
    ----------

    Update time:  O(1)
    Memory usage: O(k)

    where k is the size of the rolling window

    Notes
    -----

    Welford's algorithm is used to compute the variance,
    of which the standard deviation is the square root.

    Note that ddof must be less than window_size, otherwise
    a value error is raised during initialisation.

    Otherwise, if N-ddof is less than 0 (for variable-size
    windows), the variance is computed as NaN.

    """

    @property
    def current_value(self):
        pass
