import numpy as np
arr = np.arange(1, 13)
reshape_arr = arr.reshape(3, 4)
print(reshape_arr)
arr.flatten(reshape_arr)
print(arr.flatten(reshape_arr))