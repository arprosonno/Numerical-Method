import numpy as np

# User input
n = int(input("Enter number of data points: "))

x = []
y = []

print("Enter data points (x y) one by one:")
for _ in range(n):
    xi, yi = map(float, input().split())
    x.append(xi)
    y.append(yi)

x = np.array(x)
y = np.array(y)

# Check if x is sorted
if not np.all(np.diff(x) > 0):
    raise ValueError("x-values must be in strictly increasing order.")

# Trapezoidal rule for discrete data
integral = 0.0
for i in range(n - 1):
    h = x[i+1] - x[i]
    integral += 0.5 * h * (y[i] + y[i+1])

print(f"\nApproximate integral (discrete data) = {integral:.6f}")
