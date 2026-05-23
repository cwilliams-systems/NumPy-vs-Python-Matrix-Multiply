import numpy as np
import time
import random

matrix_size = int(input("Enter the preferred matrix size:"))

Array1 = np.random.randint(101, size = (matrix_size,matrix_size))
Array2 = np.random.randint(101, size =(matrix_size,matrix_size))
PythonArray1 = [[random.randint(0,100) for _ in range(matrix_size)] for _ in range(matrix_size)]
PythonArray2 = [[random.randint(0,100) for _ in range(matrix_size)] for _ in range(matrix_size)]

result = [[0 for _ in range(matrix_size)] for _ in range(matrix_size)]

start = time.perf_counter()

for array_1 in range(len(PythonArray1)):
   # iterate through columns of Y
   for column_2 in range(len(PythonArray2[0])):
       # iterate through rows of Y
       for row_2 in range(len(PythonArray2)):
           result[array_1][column_2] += PythonArray1[array_1][row_2] * PythonArray2[row_2][column_2]

end = time.perf_counter()
python_time = end - start

start = time.perf_counter()

NumPyResult = np.matmul(Array1,Array2)

end = time.perf_counter()
numpy_time = end - start

print(f"Python time:{python_time} seconds")
print(f"NumPy time: {numpy_time} seconds")
print(f"NumPy is {python_time/numpy_time} times faster")



