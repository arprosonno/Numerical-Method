# False Position (Regula Falsi) Method for solving polynomial equations

def f(coeffs, x):
    """Evaluate polynomial at x."""
    return sum(c * x**p for p, c in enumerate(coeffs))

# Get input
highest_power = int(input("Enter highest power of the polynomial: "))
coeffs = []
for p in range(highest_power, -1, -1):
    coef = float(input(f"Enter coefficient for x^{p}: "))
    coeffs.append(coef)
coeffs.reverse()  # index = power

a = float(input("Enter first guess (a): "))
b = float(input("Enter second guess (b): "))
steps = int(input("Enter number of steps: "))

# Display polynomial
equation = " + ".join(
    f"{c}x^{p}" if p > 1 else (f"{c}x" if p == 1 else f"{c}")
    for p, c in enumerate(coeffs[::-1])
)
print("\nPolynomial equation:")
print(f"f(x) = {equation}")

# Check initial signs
if f(coeffs, a) * f(coeffs, b) > 0:
    print("No sign change between a and b. Method may fail.")
else:
    print("\nFalse Position Method Steps:")
    for i in range(steps):
        fa, fb = f(coeffs, a), f(coeffs, b)
        if fb - fa == 0:
            print("Division by zero detected. Stopping.")
            break
        c = b - fb * (b - a) / (fb - fa)
        fc = f(coeffs, c)
        print(f"Step {i+1}: c = {c}  | f(c) = {fc}")
        if fa * fc < 0:
            b = c
        else:
            a = c

    print(f"\nApproximate root after {steps} steps: {c}")
