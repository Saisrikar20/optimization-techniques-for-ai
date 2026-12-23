# Optimization Techniques for AI — Practical & Learning Repository

This repository serves as both my **college Optimization Techniques practical record (aligned with the MA23434 / Optimization syllabus)** and my **personal learning workspace** for building intuition around classical and modern optimization algorithms used in Operations Research and Artificial Intelligence.

Rather than treating optimization as a black box, every notebook follows a **from-scratch first** philosophy: implementing core algorithms directly in **NumPy** before validating and comparing results against production solvers such as **SciPy** (`scipy.optimize`) and **PuLP**.

---

## Repository Structure

```plaintext
optimization-techniques-for-ai/
│
├── README.md
├── MA23434_LAB1.ipynb                           # Original college Lab 1 submission
│
├── Unit-1-Introduction-to-Optimization/
│   ├── 01_Convex_Sets.ipynb
│   ├── 02_Linear_Optimization.ipynb
│   ├── 03_Graphical_Method.ipynb
│   ├── 04_Simplex_Method.ipynb
│   ├── 05_Primal_Penalty_Method.ipynb
│   └── 06_Two_Phase_Method.ipynb
│
├── Unit-2-Transportation-Assignment/
│   ├── 01_Vogels_Approximation.ipynb
│   ├── 02_MODI_Method.ipynb
│   ├── 03_Degeneracy.ipynb
│   ├── 04_Hungarian_Method.ipynb
│   └── 05_Bandit_Algorithm.ipynb
│
├── Unit-3-Integer-Programming/
│   ├── 01_Cutting_Plane.ipynb
│   ├── 02_Branch_and_Bound.ipynb
│   └── 03_Dynamic_Programming.ipynb
│
├── Unit-4-Nonlinear-Optimization/
│   ├── 01_Newton_Raphson.ipynb
│   ├── 02_Gradient_Descent.ipynb
│   ├── 03_Jacobian_Method.ipynb
│   ├── 04_Lagrangian_Method.ipynb
│   ├── 05_KKT_Conditions.ipynb
│   └── 06_Simplex_Method.ipynb
│
└── Unit-5-Project-Scheduling/
    ├── 01_Network_Diagrams.ipynb
    ├── 02_Critical_Path_Method.ipynb
    ├── 03_Time_Charts.ipynb
    ├── 04_Resource_Leveling.ipynb
    └── 05_PERT.ipynb
```

---

## Syllabus Index & Quick Links

### Unit 1: Introduction to Optimization
| # | Topic | Notebook | Key Concepts |
|---|-------|----------|--------------|
| 01 | Convex Sets & Hulls | [01_Convex_Sets.ipynb](Unit-1-Introduction-to-Optimization/01_Convex_Sets.ipynb) | Convexity test, Graham Scan vs `ConvexHull` |
| 02 | Linear Optimization | [02_Linear_Optimization.ipynb](Unit-1-Introduction-to-Optimization/02_Linear_Optimization.ipynb) | Standard form, BFS enumeration vs `linprog` |
| 03 | Graphical Method | [03_Graphical_Method.ipynb](Unit-1-Introduction-to-Optimization/03_Graphical_Method.ipynb) | Half-planes, iso-profit lines, infeasibility |
| 04 | Simplex Method | [04_Simplex_Method.ipynb](Unit-1-Introduction-to-Optimization/04_Simplex_Method.ipynb) | Tabular Simplex, minimum ratio test, pivoting |
| 05 | Primal Penalty (Big-M) | [05_Primal_Penalty_Method.ipynb](Unit-1-Introduction-to-Optimization/05_Primal_Penalty_Method.ipynb) | Artificial variables, $-M$ penalty, infeasibility |
| 06 | Two-Phase Simplex | [06_Two_Phase_Method.ipynb](Unit-1-Introduction-to-Optimization/06_Two_Phase_Method.ipynb) | Phase I feasibility, Phase II optimality |

### Unit 2: Transportation & Assignment
| # | Topic | Notebook | Key Concepts |
|---|-------|----------|--------------|
| 01 | Vogel's Approximation | [01_Vogels_Approximation.ipynb](Unit-2-Transportation-Assignment/01_Vogels_Approximation.ipynb) | Balanced/unbalanced tables, penalty heuristic |
| 02 | MODI ($u$-$v$) Method | [02_MODI_Method.ipynb](Unit-2-Transportation-Assignment/02_MODI_Method.ipynb) | Dual potentials, stepping-stone closed loops |
| 03 | Degeneracy Resolution | [03_Degeneracy.ipynb](Unit-2-Transportation-Assignment/03_Degeneracy.ipynb) | $m+n-1$ spanning tree, $\varepsilon$-allocation via Union-Find |
| 04 | Hungarian Method | [04_Hungarian_Method.ipynb](Unit-2-Transportation-Assignment/04_Hungarian_Method.ipynb) | Row/col reduction, König line cover vs `linear_sum_assignment` |
| 05 | Multi-Armed Bandits | [05_Bandit_Algorithm.ipynb](Unit-2-Transportation-Assignment/05_Bandit_Algorithm.ipynb) | $\varepsilon$-Greedy, UCB1, Thompson Sampling regret |

### Unit 3: Integer Programming
| # | Topic | Notebook | Key Concepts |
|---|-------|----------|--------------|
| 01 | Gomory Cutting Plane | [01_Cutting_Plane.ipynb](Unit-3-Integer-Programming/01_Cutting_Plane.ipynb) | Fractional cuts, Dual Simplex vs `scipy.optimize.milp` |
| 02 | Branch and Bound | [02_Branch_and_Bound.ipynb](Unit-3-Integer-Programming/02_Branch_and_Bound.ipynb) | LP relaxation bounds, pruning, integer branching |
| 03 | Dynamic Programming | [03_Dynamic_Programming.ipynb](Unit-3-Integer-Programming/03_Dynamic_Programming.ipynb) | Bellman optimality, 0/1 Knapsack table & backtracking |

### Unit 4: Nonlinear Optimization
| # | Topic | Notebook | Key Concepts |
|---|-------|----------|--------------|
| 01 | Newton-Raphson | [01_Newton_Raphson.ipynb](Unit-4-Nonlinear-Optimization/01_Newton_Raphson.ipynb) | Hessian inversion, quadratic convergence vs `Newton-CG` |
| 02 | Gradient Descent | [02_Gradient_Descent.ipynb](Unit-4-Nonlinear-Optimization/02_Gradient_Descent.ipynb) | Fixed LR, Armijo line search, Momentum vs `BFGS` |
| 03 | Jacobian Method | [03_Jacobian_Method.ipynb](Unit-4-Nonlinear-Optimization/03_Jacobian_Method.ipynb) | Nonlinear systems & Gauss-Newton vs `least_squares` |
| 04 | Lagrangian Method | [04_Lagrangian_Method.ipynb](Unit-4-Nonlinear-Optimization/04_Lagrangian_Method.ipynb) | Equality constraints, $\nabla \mathcal{L}=0$ vs `SLSQP` |
| 05 | KKT Conditions | [05_KKT_Conditions.ipynb](Unit-4-Nonlinear-Optimization/05_KKT_Conditions.ipynb) | Active sets, complementary slackness, dual feasibility |
| 06 | Nelder-Mead Simplex | [06_Simplex_Method.ipynb](Unit-4-Nonlinear-Optimization/06_Simplex_Method.ipynb) | Derivative-free reflection/expansion/contraction |

### Unit 5: Project Scheduling
| # | Topic | Notebook | Key Concepts |
|---|-------|----------|--------------|
| 01 | Network Diagrams | [01_Network_Diagrams.ipynb](Unit-5-Project-Scheduling/01_Network_Diagrams.ipynb) | AON DAG representation, Kahn's topological sort |
| 02 | Critical Path Method | [02_Critical_Path_Method.ipynb](Unit-5-Project-Scheduling/02_Critical_Path_Method.ipynb) | Forward/backward pass, Total/Free Float vs `linprog` |
| 03 | Time Charts & Crashing | [03_Time_Charts.ipynb](Unit-5-Project-Scheduling/03_Time_Charts.ipynb) | Gantt chart with float, time-cost trade-off LP |
| 04 | Resource Leveling | [04_Resource_Leveling.ipynb](Unit-5-Project-Scheduling/04_Resource_Leveling.ipynb) | Smoothing daily resource variance within slack |
| 05 | PERT | [05_PERT.ipynb](Unit-5-Project-Scheduling/05_PERT.ipynb) | 3-point estimates, Normal CDF & Monte Carlo simulation |

---

## Standard Notebook Structure

Every practical notebook follows a consistent 8-part layout:
1. **Objective**
2. **Mathematical Concept**
3. **Algorithm Explanation**
4. **Python Implementation** (NumPy from scratch + SciPy comparison)
5. **Sample Input**
6. **Output and Visualization**
7. **Time and Space Complexity**
8. **Conclusion**

---

## Technology Stack

| Purpose | Technology |
| --- | --- |
| Practical implementation | Python |
| Execution | Google Colab / Jupyter |
| Numerical computation | NumPy |
| Visualization | Matplotlib |
| Optimization libraries | SciPy (`scipy.optimize`), PuLP |
| Version control | Git + GitHub |
