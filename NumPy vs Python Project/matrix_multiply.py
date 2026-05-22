import time
import numpy as np

# I first imported time a library used in order for me to be able
# to time the comparison of NumPy vs Python to see how fast it is.
# Then I called Numpy of course. I defined the values for my two
# matrixs.Instead of manually typing the values for arrays I used the 
# np.random function to randomize it up to a 200 x 200 matrix so
# we can really see the difference in speed we could increase the
# scale but the terminal would take more time to show it.

Array1 = np.random.randint(1, 10, size=(200, 200))
Array2 = np.random.randint(1, 10, size=(200, 200))

# This is the Python version with nested loops
start = time.perf_counter()

rows = len(Array1)
columns = len(Array2[0])

def multiply_matrix(Array1, Array2):
    global C
    if Array1.shape[1] == Array2.shape[0]:
        C = np.zeros((Array1.shape[0], Array2.shape[1]), dtype=int)
        for row in range(rows):
            for col in range(columns):
                for elt in range(len(Array2)):
                    C[row, col] += Array1[row, elt] * Array2[elt, col]
        return C
    else:
        return "Sorry, Array1 and Array2 cannot be multiplied together."

result = result = multiply_matrix(Array1, Array2)
print(result)

end = time.perf_counter()


end = time.perf_counter()
python_time = end - start
print(f"Python time: {python_time} seconds")

# This is the NumPy version which is way easier because
# NumPy has a function specifically built for this
start = time.perf_counter()

print(np.matmul(Array1,Array2))

end = time.perf_counter()
numpy_time = end - start
print(f"NumPy time: {numpy_time} seconds")

# This is what I used to compare python time and numpy time
print(f"NumPy is {python_time / numpy_time:.1f}x faster")