This project presents a simple and intuitive implementation of **Model Predictive Control (MPC)** for a one-dimensional motion system. It was developed from a practical learning need: while studying MPC, I found that many online explanations were heavily equation-driven and not always easy to follow when trying to build a clear conceptual understanding.

To make the idea easier to grasp, I created this example as a **minimal, visual, and beginner-friendly demonstration** of how MPC works in practice. This approach helped me understand the core concept much more clearly, and I hope it can do the same for others who are starting out with predictive control.

## Motivation

Model Predictive Control is often introduced through mathematical formulations, optimization terminology, and dense derivations. While those are important, they can make the first learning experience feel unnecessarily difficult.

The purpose of this project is to provide a simpler path to understanding MPC by showing:

* how the system state evolves
* how future behavior is predicted
* how different control actions are evaluated
* how the best action is selected at each step

Rather than focusing first on theory-heavy notation, this implementation focuses on **building intuition through code and visualization**.

## Overview

The system considered here is a basic 1D motion model with:

* **Position**
* **Velocity**

as the system states, and:

* **Acceleration**

as the control input.

The controller aims to move the system toward a desired target position while bringing the velocity to zero smoothly. At every step, it predicts the future system response over a finite horizon, evaluates multiple possible control sequences, and chooses the one with the lowest cost.

As in standard MPC, only the **first control input** from the optimal sequence is applied, and the process is repeated again at the next step.

## Control Objective

The controller is designed to guide the system toward:

* **Target position:** 10 m
* **Target velocity:** 0 m/s

while balancing the following:

* position tracking accuracy
* velocity regulation
* control effort minimization
* terminal state performance

## Key Features

* Clear and compact Python implementation
* Simple 1D state-space style dynamics
* Running cost and terminal cost formulation
* Brute-force optimization over a small control set
* Receding-horizon MPC logic
* Matplotlib-based visualization for better understanding

## Why this implementation is useful

This example is not intended to be the most computationally advanced MPC solver. Instead, it is designed to be one of the **simplest ways to understand the working principle of MPC**.

By keeping the model and optimization approach small and readable, the code makes it easier to see the actual control logic:

1. Predict future states
2. Evaluate possible control sequences
3. Compute a cost for each option
4. Select the best one
5. Apply the first action
6. Repeat

That simple loop is the heart of MPC, and seeing it directly in code can make the theory much easier to understand.

## Visualization

The simulation produces plots for:

* **Position vs Time**
* **Velocity vs Time**
* **Acceleration vs Time**

These plots help illustrate how the controller progressively drives the system toward the target while maintaining smooth control behavior.

## Intended Audience

This project may be useful for:

* students learning MPC for the first time
* beginners who want intuition before diving into theory
* educators looking for a simple demonstration
* developers who want a starting point before implementing more advanced MPC systems

## Final Note

This project was built as a learning tool first. It helped me make the concept of MPC much clearer when theoretical explanations alone were not enough. If you are in the same stage of learning, this example may give you a much more direct and practical understanding of how MPC actually works.
