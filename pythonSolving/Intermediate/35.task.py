# import numpy library
# Create two array
# Subtract the two array

import numpy as np

array1 = np.array([
    [1,2,3,4,5,6],
    [1,2,4,7,8,45]
])
array2 = np.array([
    [2,4,6,8,5,3],
    [12,34,65,43,21,33]
])

subtracted = np.subtract(array1, array2)

print(array1)
print(array2)
print(f"The subtracted array is {subtracted}")