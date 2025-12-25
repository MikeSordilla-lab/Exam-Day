# Write python program to create a one-dimensional array
# get element user using while loop

import numpy as np
from sympy.codegen.fnodes import elemental

num = int(input("Enter a number: "))

ar = np.zeros(num, dtype=np.int64)

i = 0

while i < num:
    element = int(input("Enter a element: "))
    ar[i] = element
    i+= 1

print(ar)

