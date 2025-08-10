import numpy as np

# Example ODE
def f(x, y):
    return x + y  # Example: dy/dx = x + y

# User input
x0 = float(input("Enter initial x0: "))
y0 = float(input("Enter initial y0: "))
h = float(input("Enter step size h: "))
n = int(input("Enter number of steps: "))

# Arrays to store values
x = np.zeros(n + 1)
y = np.zeros(n + 1)

x[0] = x0
y[0] = y0

# Euler's method loop
for i in range(n):
    y[i+1] = y[i] + h * f(x[i], y[i])
    x[i+1] = x[i] + h

# Display results
print("\nResults (Euler's Method):")
for i in range(n+1):
    print(f"x = {x[i]:.4f}, y = {y[i]:.6f}")
