import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return x**2

# user input
x_input =  3

h = 1e-5

# numerical derivative at single point
derivative_at_x = (f(x_input + h) - f(x_input)) / h
print(f"Approx derivative at x = {x_input}: {derivative_at_x}")

# generate range for plotting
x = np.linspace(-10, 10, 100)

# function values
y = f(x)

# numerical derivative (vectorized)
y_prime_num = (f(x + h) - f(x)) / h

# exact derivative for comparison
y_prime_exact = 2 * x

# plotting
plt.plot(x, y, label="f(x) = x^2")
plt.plot(x, y_prime_num, linestyle='--', label="Numerical f'(x)")
plt.plot(x, y_prime_exact, linestyle=':', label="Exact f'(x) = 2x")

# mark input point
plt.scatter(x_input, derivative_at_x)

plt.legend()
plt.xlabel("x")
plt.ylabel("y")
plt.title("Function and Derivative")
plt.grid()

plt.show()