import numpy as np

arr = np.arange(12).reshape(3, 4)
print()
print(arr[1, :])
print(arr[:, 2])

submatrix = arr[1:3, 1:3]
print(submatrix)
print()

arr_float = arr.astype(np.float64)
print(arr_float)
print("Dtype mới:", arr_float.dtype)
