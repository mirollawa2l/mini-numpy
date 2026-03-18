#errors.py
class InvalidShapeError(Exception):
    
    def __init__(self, message="Invalid shape for the given data"):
        super().__init__(message)


class DimensionMismatchError(Exception):
    
    def __init__(self, message="Array dimensions do not match"):
        super().__init__(message)


class NonNumericDataError(Exception):
    
    def __init__(self, message="Array data must contain only int or float values"):
        super().__init__(message)


class InvalidOperationError(Exception):
    
    def __init__(self, message="Invalid operation on ndarray"):
        super().__init__(message)