# Mars Explorer
### AI Fundamentals Project

**Mars Explorer** is an educational project developed for the *Fundamentals of Artificial Intelligence* course at the University of Elm o Farhang. It explores three classic AI problem-solving techniques through scenarios inspired by planetary exploration, resource optimization, and mission scheduling.

The project demonstrates how different problem characteristics require different algorithms: graph search for pathfinding, evolutionary optimization for resource allocation, and constraint-based search for task scheduling.

## Project Overview

The project consists of three independent problems:

| Problem | Objective | Algorithm |
|---|---|---|
| Safe Pathfinding | Find a path from the top-left to the bottom-right of a 5×5 grid while avoiding obstacles. | Breadth-First Search (BFS) |
| Solar Panel Optimization | Select exactly 5 out of 10 cells to maximize the total amount of captured sunlight. | Genetic Algorithm |
| Mission Task Scheduling | Assign 5 tasks to 5 time slots while satisfying power-capacity and subsystem-conflict constraints. | Backtracking |

## 1. Safe Pathfinding — Breadth-First Search (BFS)

The first problem models a rover navigating a grid containing traversable cells (`0`) and obstacles (`1`). The goal is to find a valid route from `(0, 0)` to `(4, 4)`.

- The grid is treated as an unweighted graph.
- Movement is allowed in four directions: up, down, left, and right.
- A queue and a visited set are used to implement BFS and avoid revisiting cells.
- If a route is found, the path is marked with `*`, and its coordinates and length are displayed.

BFS is suitable here because it finds a shortest path in an unweighted graph.

**Main components:** `find_path()` and `mark_path()`.

**Source code:** [question1.py](question1.py)

## 2. Solar Panel Placement — Genetic Algorithm

The second problem focuses on optimizing the placement of solar panels. Given 10 cells with sunlight values ranging from 0 to 10, the algorithm must choose exactly 5 cells to maximize the total captured sunlight.

The genetic algorithm uses the following steps:

1. Generate an initial population of 10 valid candidate solutions.
2. Evaluate each candidate using a fitness function based on total captured sunlight.
3. Select parents using three-way tournament selection.
4. Apply crossover while preserving the requirement of exactly 5 panels.
5. Apply mutation by swapping a panel cell with a non-panel cell.
6. Repeat the process for 20 generations and select the candidate with the highest fitness.

**Main components:** `make_initial_group()`, `fitness()`, `selection()`, `crossover()`, `mutation()`, and `optimize_panels()`.

**Source code:** [question2.py](question2.py)

## 3. Mission Task Scheduling — Backtracking

The third problem models the assignment of five tasks to five time slots. Each task belongs to a subsystem and has a specific power requirement. Each time slot has a limited power capacity.

A recursive backtracking algorithm searches for a valid assignment while checking these constraints:

- Each time slot can be assigned to only one task.
- A task's power requirement must not exceed the capacity of its assigned time slot.
- Tasks belonging to the same subsystem cannot be placed in adjacent time slots.

The algorithm uses constraint validation to reject invalid assignments and backtracks whenever it reaches a dead end. It stops when it finds the first valid schedule.

**Main components:** `is_valid()` and `backtrack()`.

**Source code:** [question3.py](question3.py)

## Algorithms and Concepts

- Breadth-First Search (BFS)
- Genetic Algorithms
- Fitness Functions
- Tournament Selection
- Crossover and Mutation
- Constraint Satisfaction Problems (CSP)
- Recursive Backtracking

## Project Report

The written report provides detailed explanations of the problem formulations, algorithm choices, implementation approaches, sample inputs and outputs, conclusions, and possible improvements for all three problems in Farsi.

**Report Title:** *Mars Explorer: AI Algorithms for Pathfinding, Optimization, and Task Scheduling*

📄 [Read the Project Report (PDF)](./Mars_Explorer_AI_Fundamentals_Report.pdf)

## Project Structure

```text
Mars-Explorer/
│
├── question1.py
├── question2.py
├── question3.py
├── README.md
└── Mars_Explorer_AI_Fundamentals_Report.pdf
```

## References

1. Russell, S. J., & Norvig, P. *Artificial Intelligence: A Modern Approach*.
2. Fundamentals of Artificial Intelligence course materials, taught by Dr. Azadeh Tabatabaei.
3. ChatGPT — used for coding consultation, report structure discussions, and README preparation.

## Author

**Negar Alimohammadian**

University of Elm o Farhang — Computer Science Department

- **Course:** Fundamentals of Artificial Intelligence
- **Instructor:** Dr. Azadeh Tabatabaei
- **Teaching Assistant:** Armin Zadziabari
- **Semester:** 4032

[LinkedIn Profile](YOUR_LINKEDIN_PROFILE_URL)
