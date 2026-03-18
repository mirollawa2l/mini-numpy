#ndarray.py
from typing import Any, Tuple
from validation.schemas import ArraySchema
from exceptions.errors import DimensionMismatchError
from exceptions import *
import math

class ndarray:
    dType: str
    shape: Tuple[int, ...]
    data: list
    n: int = 1
    ndim: int = 0
    def __init__(self, dType: str, shape: Tuple[int, ...], data: list):
        validated=ArraySchema(dType=dType, shape=shape, data=data)
        self.dType=validated.dType
        self.shape=validated.shape
        self.data=validated.data
        self.n=len(self.data)
        self.ndim=len(self.shape)
    @staticmethod
    def array(data,dType="int"):
        def flatten(lst: list) -> list:
            result = []
            for x in lst:
                if isinstance(x, list):
                    result.extend(flatten(x))
                else:
                    result.append(x)
            return result

        def get_shape(lst):
            if isinstance(lst, list):
                return (len(lst),) + get_shape(lst[0])
            return ()

        shape = get_shape(data)
        flat = flatten(data)

        return ndarray(dType=dType, shape=shape, data=flat)

    @staticmethod
    def zeros(shape: Tuple[int, ...], dType: str = "int"):

        size = math.prod(shape)
        data = [0]*size
        return ndarray(dType=dType, shape=shape, data=data)

    @staticmethod
    def ones(shape: Tuple[int, ...], dType: str = "int"):

        size = math.prod(shape)
        data = [1]*size
        return ndarray(dType=dType, shape=shape, data=data)
    
    @staticmethod
    def eye(m: int, n: int, k: int = 0, dType: str = "int"):
        data =[]
        for i in range(m):          # rows
            for j in range(n):      # columns
                if j-i ==k:
                    data.append(1)
                else: 
                    data.append(0)
        return ndarray(dType=dType, shape=(m,n), data=data)
    
    def flatten(self):
        return ndarray(dType=self.dType, shape=(self.n,), data=self.data.copy())
    def __str__(self):
        return f"ndarray(dType={self.dType}, shape={self.shape}, data={self.data})"

    def __repr__(self):
        return str(self)


    def ndarray_mean(self):
        total = sum(self.data)
        return total / self.n


    def ndarray_var(self):
        mean = self.ndarray_mean()
        squared_diffs = [(x - mean) ** 2 for x in self.data]
        return sum(squared_diffs) / self.n


    def ndarray_std(self):
        return math.sqrt(self.ndarray_var())
    
    #elementwise addition
    #add 2 arrays
    def __add__(self, other):
        result_data=[]
        if isinstance(other ,ndarray):
            if self.shape != other.shape:
                raise DimensionMismatchError("Shape mismatch")
            for a, b in zip(self.data, other.data):
                result_data.append(a + b)
        elif isinstance(other, int) or isinstance(other, float):
            for a in self.data:
                result_data.append(a + other)
        else:
            raise ValueError("Unsupported type for addition.")
        return ndarray(dType=self.dType, shape=self.shape, data=result_data)  

    #elementwise subtraction
    #subtract 2 arrays
    def __sub__(self, other):
        result_data=[]
        if isinstance(other ,ndarray):
            if self.shape != other.shape:
                raise DimensionMismatchError("Shape mismatch")
            for a, b in zip(self.data, other.data):
                result_data.append(a - b)
        elif isinstance(other, int) or isinstance(other, float):
            for a in self.data:
                result_data.append(a - other)
        else:
            raise ValueError("Unsupported type for subtraction.")
        return ndarray(dType=self.dType, shape=self.shape, data=result_data)  

    def __mul__(self, other):
        result_data=[]
        if isinstance(other ,ndarray):
            if self.shape != other.shape:
                raise DimensionMismatchError("Shape mismatch")
            for a, b in zip(self.data, other.data):
                result_data.append(a * b)
        elif isinstance(other, int) or isinstance(other, float):
            for a in self.data:
                result_data.append(a * other)
        else:
            raise ValueError("Unsupported type for multiplication.")
        return ndarray(dType=self.dType, shape=self.shape, data=result_data)  

    def __pow__(self, other):
        result_data=[]
        if isinstance(other ,ndarray):
            if self.shape != other.shape:
                raise DimensionMismatchError("Shape mismatch")
            for a, b in zip(self.data, other.data):
                result_data.append(a**b)
        elif isinstance(other, int) or isinstance(other, float):
            for a in self.data:
                result_data.append(a**other)
        else:
            raise ValueError("Unsupported type for power.")
        return ndarray(dType=self.dType, shape=self.shape, data=result_data)  