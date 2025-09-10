import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

# Define the differential equation dy/dt = -2y
def equation(t, y):
    return -2 * y

# Initial condition
y0 = [5]

# Time interval
t_span = (0, 10)

# Evaluation points
t_eval = np.linspace(0, 10, 100)

# Solve the differential equation
solution = solve_ivp(equation, t_span, y0, t_eval=t_eval)

# Plot the solution
plt.plot(solution.t, solution.y[0], label="y(t)", color="blue")
plt.xlabel("Time (t)")
plt.ylabel("y(t)")
plt.title("Solution of dy/dt = -2y with y(0)=5")
plt.legend()
plt.grid(True)
plt.show()