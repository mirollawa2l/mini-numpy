# schemas.py
import math
from typing import List, Tuple

from pydantic import BaseModel, field_validator, model_validator

from exceptions.errors import InvalidShapeError, NonNumericDataError


class ArraySchema(BaseModel):
    dType: str
    shape: Tuple[int, ...]
    data: List[float]

    @field_validator("dType")
    @classmethod
    def validate_dtype(cls, v: str) -> str:
        allowed = {"int", "float"}
        if v not in allowed:
            raise ValueError(f"dType must be one of {allowed}, got '{v}'")
        return v

    @field_validator("shape")
    @classmethod
    def validate_shape_positive(cls, v: Tuple[int, ...]) -> Tuple[int, ...]:
        if not v:
            raise ValueError("shape must not be empty")
        for dim in v:
            if dim <= 0:
                raise ValueError(f"All shape dimensions must be positive, got {dim}")
        return v

    @field_validator("data", mode="before")
    @classmethod
    def validate_numeric(cls, v: List) -> List[float]:
        result = []
        for i, x in enumerate(v):
            if not isinstance(x, (int, float)):
                raise NonNumericDataError(
                    f"Element at index {i} is not numeric: {x!r}"
                )
            result.append(float(x))
        return result

    @model_validator(mode="after")
    def validate_data_matches_shape(self) -> "ArraySchema":
        expected = math.prod(self.shape)
        actual = len(self.data)
        if actual != expected:
            raise InvalidShapeError(
                f"Shape {self.shape} requires {expected} elements, got {actual}"
            )
        return self