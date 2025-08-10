import numpy as np

# Input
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

# Add intercept term
X = np.vstack((np.ones(len(x)), x)).T
p = X.shape[1] - 1  # number of predictors

# Fit model using normal equation
beta = np.linalg.inv(X.T @ X) @ X.T @ y
y_pred = X @ beta

# R-squared
ss_total = np.sum((y - np.mean(y))**2)
ss_res = np.sum((y - y_pred)**2)
r2 = 1 - (ss_res / ss_total)

# Adjusted R-squared
r2_adj = 1 - ((1 - r2) * (n - 1) / (n - p - 1))

# Residuals
residuals = y - y_pred

print("\nModel coefficients:")
for i, b in enumerate(beta):
    print(f"b{i} = {b:.6f}")

print(f"\nR-squared: {r2:.6f}")
print(f"Adjusted R-squared: {r2_adj:.6f}")
print(f"Mean of residuals: {np.mean(residuals):.6f}")
print(f"Standard deviation of residuals: {np.std(residuals):.6f}")
