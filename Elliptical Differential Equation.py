import numpy as np

def poisson_solver(nx, ny, max_iter=5000, tol=1e-6):
    Lx, Ly = 1.0, 1.0  # domain size
    dx = Lx / (nx - 1)
    dy = Ly / (ny - 1)

    u = np.zeros((nx, ny))
    f = np.zeros((nx, ny))  # source term (can be changed)

    # Example: set f to zero everywhere (Laplace equation)
    # To test, user can set f[i,j] = some value here

    # Boundary conditions (Dirichlet)
    # You can modify these or get from user
    u[:, 0] = 0         # left boundary
    u[:, -1] = 0        # right boundary
    u[0, :] = 0         # bottom boundary
    u[-1, :] = 1        # top boundary (example)

    for iteration in range(max_iter):
        u_old = u.copy()
        for i in range(1, nx-1):
            for j in range(1, ny-1):
                u[i, j] = ((u[i+1, j] + u[i-1, j]) * dy**2 +
                           (u[i, j+1] + u[i, j-1]) * dx**2 -
                           f[i, j] * dx**2 * dy**2) / (2 * (dx**2 + dy**2))
        diff = np.linalg.norm(u - u_old)
        if diff < tol:
            print(f"Converged after {iteration} iterations.")
            break
    return u, dx, dy

def main():
    nx = int(input("Enter number of grid points in x (e.g., 50): "))
    ny = int(input("Enter number of grid points in y (e.g., 50): "))

    u, dx, dy = poisson_solver(nx, ny)

    # Show result as text or plot
    print("\nSolution matrix u (sample):")
    print(u)

    try:
        import matplotlib.pyplot as plt
        x = np.linspace(0, 1, nx)
        y = np.linspace(0, 1, ny)
        X, Y = np.meshgrid(x, y)
        plt.contourf(X, Y, u.T, 20, cmap='viridis')
        plt.colorbar(label='u(x,y)')
        plt.title('Poisson Equation Solution')
        plt.xlabel('x')
        plt.ylabel('y')
        plt.show()
    except ImportError:
        print("matplotlib not installed, skipping plot.")

if __name__ == "__main__":
    main()
