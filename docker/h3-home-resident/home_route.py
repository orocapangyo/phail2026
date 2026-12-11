from collections.abc import Sequence
from numbers import Real

import numpy as np


_HOME = (0.0, -0.628, 0.0, -2.513, 0.0, 1.885, 0.0)
_TOLERANCE = 0.02


def is_home_pose(q):
    """Whether the observation contains seven joints within the home interval."""
    if isinstance(q, np.ndarray) and q.ndim != 1:
        return False
    if not isinstance(q, (Sequence, np.ndarray)) or len(q) != len(_HOME):
        return False

    for value, center in zip(q, _HOME):
        if isinstance(value, np.generic):
            if value.dtype.kind not in "iuf":
                return False
            value = value.item()
        if isinstance(value, bool) or not isinstance(value, Real):
            return False
        # Comparing endpoints includes the boundaries without widening the interval.
        if not center - _TOLERANCE <= value <= center + _TOLERANCE:
            return False
    return True
