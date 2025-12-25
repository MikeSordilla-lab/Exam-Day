# write a Python Numpy program to save a given array to a text file. Using another method

import numpy as np

arr = np.array([8, 7, 6])
# file = open("num_arr.txt", "w")
# file.write(str(arr))
# file.close()

# r_rile = open("num_arr.txt", "r")
# red = r_rile.read()
# print(red)
# r_rile.close()

np.savetxt("file.txt", arr, fmt="%d")
content = np.loadtxt("file.txt", dtype=int)
print(content)
