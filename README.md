# cbse-math-solver
# CBSE & Olympiad Quadratic Equation Analyzer

A Python command-line tool built to analyze quadratic equations ($ax^2 + bx + c = 0$), bridging **CBSE Class 9-11 Algebra** with **Math Olympiad / JEE** concepts.

## Features
- **Discriminant & Root Solver:** Automatically identifies and calculates distinct real roots, repeated roots, or complex/imaginary roots ($a + bi$).
- **Parabola Vertex Finder:** Determines whether the quadratic curve has a minimum or maximum turning point and computes its $(h, k)$ coordinates.
- **Vieta's Formulas Engine:** Computes the sum of roots ($-b/a$), product of roots ($c/a$), and sum of squares ($\alpha^2 + \beta^2$).

## How to Run
1. Ensure Python 3 is installed.
2. Run the script in your terminal:
   ```bash
   python quadratic_solver.py
   ```
3. Enter the coefficients `a`, `b`, and `c` when prompted.

## What I Learned
- Translating algebraic edge cases (such as $a = 0$ or negative discriminants $D < 0$) into clean Python `if/elif/else` logic.
- Structuring mathematical operations into reusable functions.
