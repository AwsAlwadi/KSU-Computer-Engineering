import array
import numpy as np

numbers = [7, 9, 8, 6, 10]

int_array = array.array("i", numbers)
print(int_array[0])

total_sum = 0
for value in int_array:
    total_sum += value

average_value = total_sum / len(int_array)
print(f"the average is {average_value}")

numpy_array = np.array(numbers)
print(np.sum(numpy_array))
print(numpy_array.mean())