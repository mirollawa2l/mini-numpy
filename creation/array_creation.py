#array_creation.py
from typing import Any, Tuple

from core.ndarray import ndarray


def array(data):
    return ndarray.array(data)

def zeros(shape):
    return ndarray.zeros(shape=shape)

def ones(shape):
    return ndarray.ones(shape=shape)

def eye(m, n, k=0):
    return ndarray.eye(m=m, n=n, k=k)