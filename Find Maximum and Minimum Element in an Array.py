# Find maximum and minimum element in an array

def find_max_min(arr):
    max_val = arr[0]
    min_val = arr[0]

    for num in arr:
        if num > max_val:
            max_val = num
        if num < min_val:
            min_val = num

    return max_val, min_val


# Input
array = [12, 45, 7, 23, 56, 3, 89, 21]

# Function call
maximum, minimum = find_max_min(array)

# Output
print("Maximum element is:", maximum)
print("Minimum element is:", minimum)
