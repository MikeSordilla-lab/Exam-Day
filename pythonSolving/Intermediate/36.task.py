"""
import numpy module
Create two array
multiply the two array
"""

import numpy as np

ar1 = np.array([
    [1,3,4],
    [5,6,7]
])

ar2 = np.array([
    [12,33,43],
    [5,6,7]
])

multi = np.multiply(ar1, ar2)

print(multi)
