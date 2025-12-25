# Write a python program to convert an array into byte and load it as an array

import numpy as np

array = np.array([1, 4, 5, 7])
ar_byte = array.tobytes()
loaded_array = np.frombuffer(ar_byte, dtype=array.dtype)

print(loaded_array)
