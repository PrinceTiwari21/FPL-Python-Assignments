import numpy as np

n = int(input())
numbers = list(map(int, input().split()))

if len(numbers) != n:
    raise ValueError(f"Expected {n} integers, received {len(numbers)}")

arr = np.array(numbers)

print("Maximum:", arr.max())
print("Minimum:", arr.min())
print(f"Mean: {arr.mean():.2f}")
print("Elements at odd indices:", arr[1::2])
print("Array after adding 5:", arr + 5)
