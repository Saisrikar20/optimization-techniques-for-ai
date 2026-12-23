# Optimization Techniques for AI — Practical & Learning Repository

This repository serves as both my **college Optimization Techniques practical record (syllabus-aligned)** and my **personal learning workspace** for implementing optimization algorithms from scratch and validating them against standard Python optimization libraries.

---

## Repository Structure

```plaintext
optimization-techniques-for-ai/
│
├── README.md
├── MA23434_LAB1.ipynb                           # Lab 1: Graphical Method (Unit 1 — 03_Graphical_Method)
│
├── .github/
│   ├── scripts/
│   │   └── retheme_notebooks.py                 # Strips Colab metadata & applies unified Jupyter plot theme
│   └── workflows/
│       └── retheme-notebooks.yml                # GitHub Actions CI/CD auto-retheme on push
│
├── Unit-1-Introduction-to-Optimization/
├── Unit-2-Transportation-Assignment/
├── Unit-3-Integer-Programming/
├── Unit-4-Nonlinear-Optimization/
└── Unit-5-Project-Scheduling/
```

---

## Syllabus Plan

### Unit 1: Introduction to Optimization
- `01_Convex_Sets.ipynb`
- `02_Linear_Optimization.ipynb`
- `03_Graphical_Method.ipynb` *(covered in `MA23434_LAB1.ipynb`)*
- `04_Simplex_Method.ipynb`
- `05_Primal_Penalty_Method.ipynb`
- `06_Two_Phase_Method.ipynb`

### Unit 2: Transportation & Assignment
- `01_Vogels_Approximation.ipynb`
- `02_MODI_Method.ipynb`
- `03_Degeneracy.ipynb`
- `04_Hungarian_Method.ipynb`
- `05_Bandit_Algorithm.ipynb`

### Unit 3: Integer Programming
- `01_Cutting_Plane.ipynb`
- `02_Branch_and_Bound.ipynb`
- `03_Dynamic_Programming.ipynb`

### Unit 4: Nonlinear Optimization
- `01_Newton_Raphson.ipynb`
- `02_Gradient_Descent.ipynb`
- `03_Jacobian_Method.ipynb`
- `04_Lagrangian_Method.ipynb`
- `05_KKT_Conditions.ipynb`
- `06_Simplex_Method.ipynb`

### Unit 5: Project Scheduling
- `01_Network_Diagrams.ipynb`
- `02_Critical_Path_Method.ipynb`
- `03_Time_Charts.ipynb`
- `04_Resource_Leveling.ipynb`
- `05_PERT.ipynb`

---

## Standard Practical Notebook Structure

1. **Objective**
2. **Mathematical Concept**
3. **Algorithm Explanation**
4. **Python Implementation** (NumPy from scratch + SciPy/PuLP comparison)
5. **Sample Input**
6. **Output and Visualization**
7. **Time and Space Complexity**
8. **Conclusion**

---

## Automated CI/CD Notebook Re-Theming

Any `.ipynb` pushed to `main` (including notebooks exported from Google Colab) is automatically processed by `.github/workflows/retheme-notebooks.yml`:
- Strips Colab-specific metadata (`metadata.colab`, `cell.metadata.colab`, and auto-inserted Colab badges) and normalizes to standard Jupyter `nbformat 4.5`.
- Re-executes cells with a consistent Jupyter Matplotlib theme (`figure.facecolor`, typography, subtle dashed grid, clean spines, 130 DPI) and commits the updated notebook.

---

## Technology Stack

| Purpose | Technology |
| --- | --- |
| Practical implementation | Python |
| Execution | Jupyter / Google Colab |
| Numerical computation | NumPy |
| Visualization | Matplotlib |
| Optimization libraries | SciPy, PuLP |
| Automation & Version Control | Git + GitHub Actions |
