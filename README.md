# Heat Equation Simulation (1D)

## Overview
This project implements the numerical solution of the 1D heat equation using the Finite Difference Method (FTCS scheme).

## Governing Equation
∂u/∂t = α ∂²u/∂x²

## Features
- Explicit FTCS scheme
- Stability condition (r ≤ 0.5)
- Convergence study (~second-order accuracy)
- Comparison with analytical solution
- Animated visualization

## Results
![Animation](heat_equation.gif)

## Key Insights
- Stability depends on r = αΔt / Δx²
- Scheme becomes unstable for r > 0.5
- Observed second-order convergence

## How to Run
```bash
pip install -r requirements.txt
python main.py