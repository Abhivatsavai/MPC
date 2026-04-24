import numpy as np
import matplotlib.pyplot as plt
from itertools import product

# ------------------------------------------------------------
# Simple 1D MPC example
# ------------------------------------------------------------
# State:
#   x = position
#   v = velocity
#
# Control:
#   a = acceleration
#
# Model:
#   x_next = x + v*dt
#   v_next = v + a*dt
#
# Goal:
#   Reach x_ref = 10 m
#   Stop with v_ref = 0 m/s
# ------------------------------------------------------------

# -----------------------------
# Parameters
# -----------------------------
dt = 1.0               # time step
horizon = 3            # prediction horizon (N)
steps = 12             # total MPC steps to simulate

x_ref = 10.0           # target position
v_ref = 0.0            # target velocity

# Cost weights (penalties)
qx = 2.0             # position error penalty
qv = 5.0               # velocity error penalty
r = 0.3             # control effort penalty

# Terminal penalties
qx_terminal = 20.0
qv_terminal = 10.0

# Allowed acceleration values for brute-force search
# Keeping this small makes the code easy to understand
candidate_accelerations = [-1.0, -0.5, 0.0, 0.5, 1.0]

# Initial state
x = 0.0
v = 2.0

# Store history for plotting
x_history = [x]
v_history = [v]
a_history = []

# ------------------------------------------------------------
# System model
# ------------------------------------------------------------
def step_dynamics(x, v, a, dt):
    x_next = x + v * dt
    v_next = v + a * dt
    return x_next, v_next

# ------------------------------------------------------------
# Cost function for one predicted sequence
# ------------------------------------------------------------
def compute_cost(x0, v0, accel_sequence):
    x_pred = x0
    v_pred = v0
    total_cost = 0.0

    # Running cost
    for a in accel_sequence:
        total_cost += qx * (x_pred - x_ref) ** 2
        total_cost += qv * (v_pred - v_ref) ** 2
        total_cost += r * (a ** 2)

        x_pred, v_pred = step_dynamics(x_pred, v_pred, a, dt)

    # Terminal cost
    total_cost += qx_terminal * (x_pred - x_ref) ** 2
    total_cost += qv_terminal * (v_pred - v_ref) ** 2

    return total_cost

# ------------------------------------------------------------
# MPC loop
# ------------------------------------------------------------
for k in range(steps):
    best_cost = float("inf")
    best_sequence = None

    # Try all possible acceleration sequences of length = horizon
    for accel_sequence in product(candidate_accelerations, repeat=horizon):
        cost = compute_cost(x, v, accel_sequence)

        if cost < best_cost:
            best_cost = cost
            best_sequence = accel_sequence

    # Apply only the first control input (this is MPC)
    best_a = best_sequence[0]
    a_history.append(best_a)
    print("Cost for current step = ", best_cost)

    # Update real state
    x, v = step_dynamics(x, v, best_a, dt)

    # Save history
    x_history.append(x)
    v_history.append(v)

# ------------------------------------------------------------
# Time arrays for plotting
# ------------------------------------------------------------
t_state = np.arange(len(x_history)) * dt
t_control = np.arange(len(a_history)) * dt

# ------------------------------------------------------------
# Plot results
# ------------------------------------------------------------
plt.figure(figsize=(10, 8))

# Position plot
plt.subplot(3, 1, 1)
plt.plot(t_state, x_history, marker='o', label='Position')
plt.axhline(x_ref, linestyle='--', label='Target Position')
plt.ylabel("Position (m)")
plt.title("Simple MPC Example: 1D Robot")
plt.grid(True)
plt.legend()

# Velocity plot
plt.subplot(3, 1, 2)
plt.plot(t_state, v_history, marker='o', label='Velocity')
plt.axhline(v_ref, linestyle='--', label='Target Velocity')
plt.ylabel("Velocity (m/s)")
plt.grid(True)
plt.legend()

# Acceleration plot
plt.subplot(3, 1, 3)
plt.step(t_control, a_history, where='post', label='Acceleration')
plt.ylabel("Acceleration (m/s²)")
plt.xlabel("Time (s)")
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()