import numpy as np

# 1. Create a linearly spaced array with 10 elements between 0 and 9
original_arr = np.linspace(0, 9, 10)
print("Original Array:")
print(original_arr)
# 2. Replace all odd numbers with -1 without modifying the original array
# Note: Since linspace creates floats, we check for values that behave as odd integers
modified_arr = original_arr.copy()
modified_arr[modified_arr % 2 != 0] = -1

print("Modified Array (odd numbers replaced with -1):")
print(modified_arr)
print("\nConfirming Original Array remains unchanged:")
print(original_arr)
# 3. Create a new array converting the original 1D array into a 2D array with 2 rows
two_d_arr = original_arr.reshape(2, -1)
print("Reshaped 2D Array (2 rows):")
print(two_d_arr)
# 4. Iterate through the original array and find the sum of all even numbers
even_sum = 0.0
for x in original_arr:
    if x % 2 == 0:
        even_sum += x

print(f"Sum of all even numbers: {even_sum}")