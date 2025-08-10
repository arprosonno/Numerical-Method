import numpy as np

def composite_trapezoidal_rule(fx, dx):
    # fx = array of function values at uniform spacing dx
    # Integral ≈ dx * ( (f0 + fn)/2 + sum of intermediate terms )
    return dx * (0.5 * fx[0] + 0.5 * fx[-1] + np.sum(fx[1:-1]))

def get_function():
    print("Enter your function f(x) using Python syntax (e.g., np.sin(x), x**2, np.exp(-x)):")
    expr = input("f(x) = ")
    def f(x):
        return eval(expr, {"np": np, "x": x})
    return f

def compute_coefficients(f, a, b, N, num_points=1000):
    L = (b - a) / 2
    x = np.linspace(a, b, num_points)
    dx = (b - a) / (num_points - 1)
    fx = f(x)

    a0 = (1/(2*L)) * composite_trapezoidal_rule(fx, dx)

    a_coeffs = []
    b_coeffs = []

    for n in range(1, N+1):
        cos_vals = np.cos(n * np.pi * (x - a) / L)
        sin_vals = np.sin(n * np.pi * (x - a) / L)

        an = (1/L) * composite_trapezoidal_rule(fx * cos_vals, dx)
        bn = (1/L) * composite_trapezoidal_rule(fx * sin_vals, dx)

        a_coeffs.append(an)
        b_coeffs.append(bn)

    return a0, a_coeffs, b_coeffs

def fourier_series(a0, a_coeffs, b_coeffs, a, b, x_vals):
    L = (b - a) / 2
    series = a0 * np.ones_like(x_vals)
    for n, (an, bn) in enumerate(zip(a_coeffs, b_coeffs), start=1):
        series += an * np.cos(n * np.pi * (x_vals - a) / L) + bn * np.sin(n * np.pi * (x_vals - a) / L)
    return series

if __name__ == "__main__":
    print("Continuous Fourier Series Approximation (no matplotlib, no scipy)")

    a = float(input("Enter start of interval a: "))
    b = float(input("Enter end of interval b: "))
    N = int(input("Enter number of Fourier terms N: "))

    f = get_function()

    print("Computing Fourier coefficients...")
    a0, a_coeffs, b_coeffs = compute_coefficients(f, a, b, N)

    print(f"\na0 = {a0:.6f}")
    for i, (an, bn) in enumerate(zip(a_coeffs, b_coeffs), start=1):
        print(f"a{i} = {an:.6f}, b{i} = {bn:.6f}")

    # Show Fourier series approx at sample points
    x_samples = np.linspace(a, b, 10)
    f_samples = f(x_samples)
    fs_samples = fourier_series(a0, a_coeffs, b_coeffs, a, b, x_samples)

    print("\nSample values at points x:")
    for xi, fval, fsval in zip(x_samples, f_samples, fs_samples):
        print(f"x = {xi:.4f}, f(x) = {fval:.6f}, Fourier approx = {fsval:.6f}")
