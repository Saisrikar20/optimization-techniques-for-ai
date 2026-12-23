# Optimization Techniques for AI

> **College Practical Record (MA23434) & Personal Optimization Learning Repository**

This repository combines my **college Optimization Techniques laboratory coursework** with my **independent self-study** into the mathematical foundations and algorithmic implementations that power Operations Research, Machine Learning, and AI decision systems.

### Guiding Principle
Rather than relying solely on black-box solvers, each topic is approached **from first principles**:
1. Build the core algorithm **from scratch using NumPy** to internalize every mathematical step.
2. Validate and benchmark the custom implementation against production solvers like **SciPy** (`scipy.optimize`) and **PuLP**.

---

## Current Repository Contents

```plaintext
optimization-techniques-for-ai/
├── README.md
├── MA23434_LAB1.ipynb                      # Lab 1: Graphical Method for 2D LPP (Unit 1)
└── .github/
    ├── scripts/retheme_notebooks.py        # Normalizes Colab exports to Jupyter & themes plots
    └── workflows/retheme-notebooks.yml     # GitHub Actions CI/CD workflow on push
```

### Completed Notebooks
| Lab / File | Unit Mapping | Topics Covered |
| --- | --- | --- |
| [MA23434_LAB1.ipynb](MA23434_LAB1.ipynb) | Unit 1 — Graphical Method | 2D constraint plotting, feasible region shading, corner-point evaluation ($Z = 3x + 4y$), and infeasible LP detection |

---

## Syllabus Roadmap (Units 1–5)

As coursework and independent implementations progress, notebooks will be organized across the five syllabus units below:

<details open>
<summary><strong>Unit 1: Introduction to Optimization</strong></summary>

- [ ] `01_Convex_Sets.ipynb` — Convex combinations, half-spaces, and convex hull verification
- [ ] `02_Linear_Optimization.ipynb` — Standard LP form and Basic Feasible Solutions (BFS)
- [x] `03_Graphical_Method.ipynb` — 2D feasible regions, corner-point evaluation, and infeasibility *(covered in [MA23434_LAB1.ipynb](MA23434_LAB1.ipynb))*
- [ ] `04_Simplex_Method.ipynb` — Tabular Simplex, minimum ratio test, and pivoting
- [ ] `05_Primal_Penalty_Method.ipynb` — Big-M method for mixed ($\le, \ge, =$) constraints
- [ ] `06_Two_Phase_Method.ipynb` — Phase I feasibility and Phase II optimality

</details>

<details>
<summary><strong>Unit 2: Transportation & Assignment</strong></summary>

- [ ] `01_Vogels_Approximation.ipynb` — Penalty-based Initial Basic Feasible Solution (IBFS)
- [ ] `02_MODI_Method.ipynb` — $u$-$v$ dual potentials and stepping-stone cycles
- [ ] `03_Degeneracy.ipynb` — Resolving $m + n - 1$ basis degeneracy via $\varepsilon$-allocation
- [ ] `04_Hungarian_Method.ipynb` — Optimal 1-to-1 assignment via row/column reduction & König cover
- [ ] `05_Bandit_Algorithm.ipynb` — Exploration vs. exploitation ($\varepsilon$-Greedy, UCB1, Thompson Sampling)

</details>

<details>
<summary><strong>Unit 3: Integer Programming</strong></summary>

- [ ] `01_Cutting_Plane.ipynb` — Gomory fractional cuts & Dual Simplex re-optimization
- [ ] `02_Branch_and_Bound.ipynb` — LP-relaxation search tree, pruning, and integer branching
- [ ] `03_Dynamic_Programming.ipynb` — Bellman optimality, 0/1 Knapsack, and backtracking

</details>

<details>
<summary><strong>Unit 4: Nonlinear Optimization</strong></summary>

- [ ] `01_Newton_Raphson.ipynb` — Second-order Hessian updates and quadratic convergence
- [ ] `02_Gradient_Descent.ipynb` — Fixed step, Armijo backtracking line search, and Momentum
- [ ] `03_Jacobian_Method.ipynb` — Nonlinear systems & Gauss-Newton least squares
- [ ] `04_Lagrangian_Method.ipynb` — Equality-constrained optimization ($\nabla \mathcal{L}(x, \lambda) = 0$)
- [ ] `05_KKT_Conditions.ipynb` — Inequality constraints, dual feasibility, and complementary slackness
- [ ] `06_Simplex_Method.ipynb` — Nelder-Mead derivative-free downhill simplex search

</details>

<details>
<summary><strong>Unit 5: Project Scheduling</strong></summary>

- [ ] `01_Network_Diagrams.ipynb` — Activity-on-Node (AON) DAGs and topological sorting
- [ ] `02_Critical_Path_Method.ipynb` — Forward/backward pass, floats, and Critical Path
- [ ] `03_Time_Charts.ipynb` — Gantt charts and time-cost trade-off (project crashing)
- [ ] `04_Resource_Leveling.ipynb` — Smoothing daily resource demand within float windows
- [ ] `05_PERT.ipynb` — Three-point $(a, m, b)$ duration estimates, variance, and completion probabilities

</details>

---

## Standard Practical Notebook Structure

Every practical notebook follows a consistent 8-section format:

1. **Objective** — Clear problem statement and learning goal
2. **Mathematical Concept** — Formal definitions, equations, and optimality conditions
3. **Algorithm Explanation** — Step-by-step pseudocode and edge-case handling
4. **Python Implementation** — Clean NumPy implementation from scratch + SciPy/PuLP comparison
5. **Sample Input** — Representative test cases (including edge/infeasible cases)
6. **Output and Visualization** — Printed metrics and Matplotlib plots
7. **Time and Space Complexity** — Asymptotic analysis and solver trade-offs
8. **Conclusion** — Key takeaways and comparison summary

---

## Automated Notebook Normalization & Re-Theming (CI/CD)

Notebooks created in Google Colab often carry Colab-specific metadata and inconsistent default plot styling. Pushing any `.ipynb` to `main` triggers [.github/workflows/retheme-notebooks.yml](.github/workflows/retheme-notebooks.yml), which runs [.github/scripts/retheme_notebooks.py](.github/scripts/retheme_notebooks.py) to:

- Strip Colab metadata (`metadata.colab`, `cell.metadata.colab`, and auto-inserted Colab header badges) and normalize to standard Jupyter `nbformat 4.5`.
- Re-execute code cells and re-render Matplotlib figures under a pure-black theme (`#000000` / `#0d1117` canvas, high-contrast labels, dashed gridlines, and automatic color remapping for dark backgrounds).
- Build a **pure-black HTML notebook viewer** (black page background, dark code blocks with syntax highlighting, and dark text blocks) and publish it to the `gh-pages` branch (`https://saisrikar20.github.io/optimization-techniques-for-ai/` once GitHub Pages is pointed to `gh-pages`).

To run the normalization, dark re-theming, and HTML site build locally:
```bash
python .github/scripts/retheme_notebooks.py --build-site _site
```

---

## Technology Stack

| Purpose | Technology |
| --- | --- |
| Language | Python |
| Notebooks | Jupyter / Google Colab |
| Numerical Computing | NumPy |
| Visualization | Matplotlib |
| Optimization Solvers | SciPy (`scipy.optimize`), PuLP |
| CI/CD & Version Control | Git + GitHub Actions |
