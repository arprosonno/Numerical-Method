import numpy as np

# ===== User Input =====
n = int(input("Enter number of variables: "))

print(f"Enter the symmetric positive-definite matrix A row by row ({n} elements per row):")
A = []
for i in range(n):
    row = list(map(float, input(f"Row {i+1}: ").split()))
    while len(row) != n:
        print(f"Please enter exactly {n} numbers.")
        row = list(map(float, input(f"Row {i+1}: ").split()))
    A.append(row)
A = np.array(A)

print(f"Enter the constants vector b ({n} elements):")
b = list(map(float, input().split()))
while len(b) != n:
    print(f"Please enter exactly {n} numbers.")
    b = list(map(float, input().split()))
b = np.array(b)

# ===== Cholesky Decomposition =====
L = np.linalg.cholesky(A)

# Forward substitution (L*y = b)
y = np.zeros(n)
for i in range(n):
    y[i] = (b[i] - np.dot(L[i, :i], y[:i])) / L[i, i]

# Backward substitution (Lᵀ*x = y)
x = np.zeros(n)
for i in range(n-1, -1, -1):
    x[i] = (y[i] - np.dot(L.T[i, i+1:], x[i+1:])) / L.T[i, i]

# ===== Output =====
print("\nL matrix (Cholesky factor):")
print(L)
print("\nSolution:")
for i in range(n):
    print(f"x{i+1} = {x[i]}")
