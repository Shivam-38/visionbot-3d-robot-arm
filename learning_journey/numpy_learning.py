"""Numpy is pythons library used for numerical calculations and working with arrays.
An image is essentially a collection of numerical pixels values."""

"""Opencv uses BGR, not RGB."""

"""First, import Numpy"""
import numpy as np 

"""creates an array"""
numbers = np.array([10, 20, 30, 40, 50])

"""type prints the class, shape prints the dimension of an array, size prints the total elements in an array
and .ndim returns number of dimension"""
print(numbers)
print(type(numbers))
print(numbers.shape)
print(numbers.size)
print(numbers.ndim)

