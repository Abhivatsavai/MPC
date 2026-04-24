# Model Predictive Control (MPC) — Simple Python model

A minimal, visual implementation of Model Predictive Control (MPC) for a 1D motion system using Python and matplotlib.  
The focus is on intuition: understanding MPC through code and simulation rather than heavy theory.

---

## What this does

Simulates a 1D system with:
- **State**: position `x`, velocity `v`  
- **Control input**: acceleration `u`

At each timestep, the controller:
1. Predicts future states over a finite horizon  
2. Evaluates candidate control sequences  
3. Minimizes a cost function  
4. Applies only the first control input (receding horizon)

---

## Inputs required for MPC

To build an MPC controller, you need:

- **System model**
  - State transition equations
- **Prediction horizon `N`**
- **Cost weights**
  - `Qx`: position tracking  
  - `Qv`: velocity tracking  
  - `R`: control effort  
  - `Qf`: terminal cost  
- **Reference targets**
  - Desired position and velocity  
- **Constraints (optional)**
  - Bounds on control or states  
- **Optimizer / search method**
  - (Brute force in this example)

---

## Control objective

Drive the system to:
- Position: **10 m**
- Velocity: **0 m/s**

while keeping motion smooth and control effort low.

---

## Visualization

The simulation generates:
- Position vs Time  
- Velocity vs Time  
- Acceleration vs Time  

These help visualize how the controller reaches the target smoothly.

---

## Why this repo

This is a **learning-focused implementation**, not an optimized solver.  
It’s designed to clearly show how prediction + optimization produce control.

---
