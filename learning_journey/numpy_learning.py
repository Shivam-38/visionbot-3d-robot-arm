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

"""2d array"""
numbers2 = np.array([[10, 20, 30],
                    [40, 50, 60],
                    [70, 80, 90]])

print(numbers2)
print(numbers2.shape)
"""access array elements"""
print(numbers2[1,0])

import cv2
import numpy as np

cam = cv2.VideoCapture(0)

ret, frame = cam.read()

print(type(frame))
print(frame.shape)
print(frame.size)
print(frame.ndim)

cam.release()

