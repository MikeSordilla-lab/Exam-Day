"""
import numpy module
create a new array of given shape and type, filled with one
user should give the shape value on run time
"""

import numpy as np

user_input_col = int(input("Enter the column shape: "))
user_input_row = int(input("Enter the row shape: "))

arr = np.ones((user_input_row, user_input_col), dtype=np.int64)
print(arr)