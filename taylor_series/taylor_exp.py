import numpy as np
import matplotlib.pyplot as plt

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

def taylor_expansion(x, n, a):
    result = 0
    for k in range(n + 1):
        result += ((x - a) ** k) / factorial(k)
    return np.exp(a) * result

x = np.linspace(0, 5, 100)
y = np.exp(x)

a = 0
n = 10

taylor_y = taylor_expansion(x, n, a)
error = np.abs(y - taylor_y)

plt.plot(x, y, label='exp(x)')
plt.plot(x, taylor_y, label=f'Taylor Expansion around a={a}')
plt.plot(x, error, label='Error', linestyle='--')

plt.title("Taylor Approximation of exp(x)")
plt.xlabel("x")
plt.ylabel("y")

plt.xlim(0, 5)
plt.ylim(0, np.exp(5))

plt.grid(True)
plt.legend()
plt.show()