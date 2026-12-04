# Thermal Process Control Simulator

A Python-based thermal process simulator that models a heating system and compares the performance of classical feedback controllers: **P, PI, and PID**.

The project explores the fundamentals of automatic control by simulating the temperature evolution of a thermal system, implementing different control strategies, and evaluating their performance using common control-system metrics.

## Overview

The simulator represents a simplified thermal process in which a heating element supplies energy to a system while heat is continuously lost to the surrounding environment.

The main objective is to regulate the system temperature so that it reaches and maintains a desired reference temperature (setpoint).

The project currently focuses on:

- Thermal process mathematical modeling.
- Numerical simulation using the Euler method.
- Implementation of P, PI, and PID controllers.
- Performance evaluation of each controller.
- Comparative visualization of controller responses.

## Mathematical Model

The thermal process is described by the following differential equation:

\[
C_{th}\frac{dT}{dt}=P-K(T-T_{amb})
\]

Where:

| Parameter | Description | Unit |
|---|---|---|
| \(C_{th}\) | Thermal capacity | J/°C |
| \(T\) | System temperature | °C |
| \(T_{amb}\) | Ambient temperature | °C |
| \(P\) | Heater power | W |
| \(K\) | Heat loss coefficient | W/°C |

The equation describes the balance between the energy supplied by the heater and the heat lost to the environment.

The temperature evolution is calculated numerically using the **Forward Euler method**.

## Implemented Controllers

The simulator currently includes three classical feedback controllers:

### 1. Proportional Controller (P)

The controller output is proportional to the difference between the setpoint and the measured temperature.

### 2. Proportional-Integral Controller (PI)

The PI controller combines proportional and integral actions to reduce steady-state error.

### 3. Proportional-Integral-Derivative Controller (PID)

The PID controller combines proportional, integral, and derivative actions to improve the transient response and regulate the system temperature.

Each controller is tested independently using the same thermal process model and simulation conditions.

## Performance Evaluation

The simulator evaluates controller performance using the following metrics:

| Metric | Description |
|---|---|
| Rise Time | Time required for the response to move between specified percentage thresholds. |
| Settling Time | Time required for the response to enter and remain within a defined tolerance band. |
| Overshoot | Maximum response excursion above the setpoint, expressed as a percentage of the setpoint step amplitude. |
| Steady-State Error | Difference between the reference temperature and the final simulated temperature. |

The calculated metrics are displayed in a comparative table, allowing the performance of the P, PI, and PID controllers to be analyzed.

## Visualization

The simulator generates temperature-response plots for all three controllers.

These plots make it possible to compare:
- Transient response.
- Rise time.
- Overshoot.
- Settling behavior.
- Steady-state performance.

## Technologies Used

- **Python** — Main programming language.
- **NumPy** — Numerical computations and array operations.
- **Matplotlib** — Data visualization and plotting.

## Project Structure

```text
Thermal-Process-Control-Simulator/
│
├── main.py
├── controllerP.py
├── controllerPI.py
├── controllerPID.py
├── sys_performances.py
│
└── README.md
```

| File | Purpose |
|---|---|
| `main.py` | Runs the simulation, compares controllers, and displays results. |
| `controllerP.py` | Implements the proportional controller. |
| `controllerPI.py` | Implements the proportional-integral controller. |
| `controllerPID.py` | Implements the proportional-integral-derivative controller. |
| `sys_performances.py` | Contains performance evaluation functions. |

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd Thermal-Process-Control-Simulator
```

Install the required dependencies:

```bash
pip install numpy matplotlib
```

Run the simulator:

```bash
python main.py
```

## Current Status

The project currently supports:

- [x] Thermal process mathematical model.
- [x] Numerical simulation using Euler integration.
- [x] P controller implementation.
- [x] PI controller implementation.
- [x] PID controller implementation.
- [x] Rise time calculation.
- [x] Settling time calculation.
- [x] Overshoot calculation.
- [x] Steady-state error calculation.
- [x] Comparative controller performance table.
- [x] Temperature response visualization.

## Future Development

Potential extensions currently being considered include:

- Heater power visualization and analysis.
- External disturbance simulation.
- More realistic thermal models.
- State-space representation and system stability analysis.
- Controllability and observability analysis.
- Automatic PID parameter tuning.
- System identification.
- Machine learning-based controller optimization.
- Interactive simulation interface.

These are possible future directions and are not part of the current implementation.

## Motivation

This project is developed as a practical way to explore the relationship between mathematical system models, numerical simulation, and automatic control theory.

Its purpose is to understand how different feedback control strategies behave when applied to the same physical process, while gradually expanding the simulator with more advanced control-system concepts.

---

**Project Status:** In Development

**Language:** Python
