import abc
from collections.abc import Iterator
from itertools import chain


class RollingPairwise(Iterator):
    """
    Baseclass for rolling iterators over two iterables.

    """
    def __init__(self, iterable_1, iterable_2, window_size, window_type="fixed"):
        self.window_type = window_type
        self.window_size = _validate_window_size(window_size)
        self._iterator_1 = iter(iterable_1)
        self._iterator_2 = iter(iterable_2)
        self._filled = self.window_type == "fixed"

        if window_type == "fixed":
            self._init_fixed()

        elif window_type == "variable":
            self._init_variable()

        else:
            raise ValueError(f"Unknown window_type '{window_type}'")

    def __repr__(self):
        return "RollingPairwise(operation='{}', window_size={}, window_type='{}')".format(
            self.__class__.__name__, self.window_size, self.window_type
        )

    def _next_fixed(self):
        pass

    def _next_variable(self):
        # while the window size is not reached, add new values
        pass

    def __next__(self):

        if self.window_type == "fixed":
            return self._next_fixed()

        if self.window_type == "variable":
            return self._next_variable()

        raise NotImplementedError(f"next() not implemented for {self.window_type}")

    @property
    @abc.abstractmethod
    def current_value(self):
        """
        Return the current value of the window
        """
        pass

    @property
    @abc.abstractmethod
    def _obs(self):
        """
        Return the number of observations in the window
        """
        return 0

    @abc.abstractmethod
    def _init_fixed(self):
        """
        Intialise as a fixed-size window
        """
        pass

    @abc.abstractmethod
    def _init_variable(self):
        """
        Intialise as a variable-size window
        """
        pass

    @abc.abstractmethod
    def _remove_old(self):
        """
        Remove the oldest value from the window, decreasing window size by 1
        """
        pass

    @abc.abstractmethod
    def _add_new(self, new_1, new_2):
        """
        Add a new value to the window, increasing window size by 1
        """
        pass

    @abc.abstractmethod
    def _update_window(self, new_1, new_2):
        """
        Add a new value to the window and remove the oldest value from the window
        """
        pass


def _validate_window_size(k):
    """
    Check if k is a positive integer
    """
    pass
