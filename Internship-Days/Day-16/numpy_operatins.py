import numpy as np
import time

print("===== NUMPY OPERATIONS DEMO =====\n")

print("1D, 2D, 3D Arrays")

arr1 = np.array([1, 2, 3, 4, 5])
print("1D Array:", arr1)

arr2 = np.array([[1, 2, 3],
                 [4, 5, 6]])
print("\n2D Array:\n", arr2)

arr3 = np.array([[[1, 2], [3, 4]],
                 [[5, 6], [7, 8]]])
print("\n3D Array:\n", arr3)

print("\nShape of arr2:", arr2.shape)
print("Dimensions of arr3:", arr3.ndim)

print("\nMathematical Operations")

a = np.array([10, 20, 30])
b = np.array([1, 2, 3])

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Square Root:", np.sqrt(a))

print("\nBroadcasting")

matrix = np.array([[1, 2, 3],
                   [4, 5, 6]])

print("Original Matrix:\n", matrix)
print("Matrix + 10:\n", matrix + 10)

print("\nStatistical Functions")

data = np.array([10, 20, 30, 40, 50])

print("Mean:", np.mean(data))
print("Median:", np.median(data))
print("Standard Deviation:", np.std(data))
print("Sum:", np.sum(data))
print("Min:", np.min(data))
print("Max:", np.max(data))

print("\nNumPy vs Python List Performance")

size = 1_000_000

py_list = list(range(size))
start = time.time()
py_result = [x * 2 for x in py_list]
print("Python list time:", time.time() - start)

np_array = np.arange(size)
start = time.time()
np_result = np_array * 2
print("NumPy array time:", time.time() - start)

print("\nRandom Data Generation")

random_array = np.random.rand(3, 3)
print("Random 3x3 Array:\n", random_array)

random_int = np.random.randint(1, 100, size=(5,))
print("Random Integers:", random_int)

print("\nOptimized Calculations")

numbers = np.arange(1, 11)
squared = numbers ** 2
print("Numbers:", numbers)
print("Squared:", squared)

print("\nArray Structure Information")

print("Shape:", arr2.shape)
print("Size:", arr2.size)
print("Data Type:", arr2.dtype)

print("\n===== END OF SCRIPT =====")
