import numpy as np
import matplotlib.pyplot as plt

def solve_heat_equation(N, L, T, alpha):
    x = np.linspace(0, L, N)
    
    r = 0.25
    dx = L / (N - 1)
    dt = r * dx**2 / alpha

    u = np.sin(np.pi * x)
    u[0] = 0
    u[-1] = 0

    m = int(T / dt)

    U = []
    time_steps = []

    # store initial condition
    U.append(u.copy())
    time_steps.append(0)

    for i in range(m):
        u_new = u.copy()

        for j in range(1, N - 1):
            u_new[j] = u[j] + r * (u[j+1] - 2*u[j] + u[j-1])

        u = u_new

        U.append(u.copy())
        time_steps.append((i+1)*dt)

    U = np.array(U)

    # exact solution
    u_exact = np.sin(np.pi * x) * np.exp(-(np.pi**2) * T)

    return U, time_steps, x, u_exact

N_values = [51,101,201,401]

errors = []
h_values = []

for N in N_values:
    U, time_steps, x, u_exact = solve_heat_equation(N,1,0.1,1)

    error = np.linalg.norm(U[-1] - u_exact) / np.sqrt(N)
    dx = 1 / int(N-1)

    errors.append(error)
    h_values.append(dx)

print(errors)

for i in range(len(N_values)-1):
    p = np.log(errors[i] / errors[i+1]) / np.log(h_values[i] / h_values[i+1])
    print(p)
    
U1, time_steps1, x1, u_exact1 = solve_heat_equation(51,1,0.1,1)
fig, ax = plt.subplots()
line, = ax.plot(x1, U1[0])

ax.set_xlim(0,1)
ax.set_ylim(0,1)

def update(frame):
    line.set_ydata(U1[frame])
    return line,
    
from matplotlib.animation import FuncAnimation
from IPython.display import HTML

anim = FuncAnimation(fig, update, frames = range(0,len(U1),20), interval = 30) 

HTML(anim.to_jshtml())
anim.save("heat_equation.gif", writer="pillow")