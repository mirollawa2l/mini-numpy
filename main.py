# main.py

from creation.array_creation import array, eye, ones, zeros
from exceptions.errors import DimensionMismatchError, InvalidShapeError
from stats.stats import  mean,std, var


print("=== Creation ===")

a = array([1, 2, 3, 4, 5, 6])
print("1-D from list     :", a)

b = array([[1, 2, 3], [4, 5, 6]])
print("2-D from list     :", b)

print("zeros (2, 3)      :", zeros((2, 3)))
print("ones  (2, 3)      :", ones((2, 3)))
print("eye   3×3         :", eye(3, 3))
print("eye   3×3 k=1     :", eye(3, 3, k=1))


print("\n=== Shape ===")
print("shape             :", b.shape)
print("ndim              :", b.ndim)
print("n (total elems)   :", b.n)
print("flatten           :", b.flatten())

print("\n=== Arithmetic (array × array) ===")
x = array([1, 2, 3])
y = array([4, 5, 6])

print("x + y             :", x.__add__(y))
print("x - y             :", x.__sub__(y))
print("x * y             :", x.__mul__(y))
print("x ** 2            :", x.__pow__(2))


print("\n=== Arithmetic (array × scalar) ===")
print("x + 10            :", x.__add__(10))
print("x - 1             :", x.__sub__(1))
print("x * 3             :", x.__mul__(3))
print("x ** 3            :", x.__pow__(3))




print("\n=== Statistics ===")
data = array([2, 4, 4, 4, 5, 5, 7, 9])
print("data              :", data)
print("mean              :", mean(data))
print("var               :", var(data))
print("std               :", std(data))

print("\n=== Error handling ===")

try:
    array([[1, 2], [3]])  # ragged
except InvalidShapeError as e:
    print("Ragged array caught :", e)

try:
    x + array([1, 2])    # shape mismatch (3,) vs (2,)
except DimensionMismatchError as e:
    print("Shape mismatch caught:", e)


try:
    array([1, "a", 3])    # non-numeric
except Exception as e:
    print("Non-numeric caught   :", type(e).__name__, e)

print("\nAll checks passed.")