import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# USER INPUT
v0 = float(input("Enter initial velocity (m/s): "))
angle_deg = float(input("Enter angle (degrees): "))

# CONSTANTS
g = 9.81
k = 0.1
dt = 0.05

angle = np.radians(angle_deg)

vx = v0 * np.cos(angle)
vy = v0 * np.sin(angle)

x, y = 0, 0

x_vals = []
y_vals = []

# SIMULATION LOOP
while y >= 0:
    x_vals.append(x)
    y_vals.append(y)

    v = np.sqrt(vx**2 + vy**2)

    ax = -k * vx * v
    ay = -g - k * vy * v

    vx += ax * dt
    vy += ay * dt

    x += vx * dt
    y += vy * dt

# PLOTTING
fig, ax = plt.subplots()
ax.set_xlim(0, max(x_vals))
ax.set_ylim(0, max(y_vals))

line, = ax.plot([], [], lw=2)

def update(frame):
    line.set_data(x_vals[:frame], y_vals[:frame])
    return line,

ani = FuncAnimation(fig, update, frames=len(x_vals), interval=30)

plt.title("Projectile Motion with Air Resistance")
plt.xlabel("Distance (m)")
plt.ylabel("Height (m)")
plt.grid()

plt.show()