# RoboDliver — Robot Delivery Route Planner

A delivery robot moves on a 10×10 grid and finds the cheapest route to its goal using **Uniform Cost Search (UCS)** and **A\***, with a live animation of the search thinking, the optimal path being drawn, and the robot driving it.

**Live demo:** https://abdo-barakat-cs.github.io/robodliver/

![RoboDliver web interface](screenshot.jpg)

## What it does

- 10×10 chessboard-style grid with a robot, a goal parcel, walls and slow zones
- Four built-in maps: Open Grid, Grid with Walls, Slow Area Avoidance, and Goal Surrounded by Walls (no solution)
- Choose **UCS**, **A\***, or **Compare** both on the same map
- Watch the algorithm explore cell by cell, then draw the optimal path and drive the robot along it
- Edit the grid yourself: add walls or slow cells, move the start and the goal
- Stats after every run: path cost, steps, and expanded nodes

## How it works

Movement is allowed in four directions (up, down, left, right). Entering an empty cell costs **1**, entering a slow zone costs **3**, and walls cannot be entered.

- **UCS** expands the cell with the lowest accumulated cost `g(n)`.
- **A\*** expands the cell with the lowest `f(n) = g(n) + h(n)`, where `h(n)` is the Manhattan distance to the goal. The heuristic never overestimates, so A\* still returns the optimal path — it just explores far fewer cells.

## Results

Verified on the built-in maps (web version matches the Python version exactly):

| Map | Algorithm | Path cost | Steps | Expanded nodes |
|---|---|---|---|---|
| Grid with Walls | UCS | 20 | 20 | 47 |
| Grid with Walls | A\* | 20 | 20 | 22 |
| Slow Area Avoidance | UCS | 13 | 13 | 78 |
| Slow Area Avoidance | A\* | 13 | 13 | 16 |

Both algorithms always find the same optimal cost; A\* gets there while expanding roughly half to one fifth of the nodes.

## Tech

- **Web version:** HTML, CSS and JavaScript (`index.html`, no build step)
- **Original version:** Python with a Tkinter GUI (`python/` folder)

## Run it

- **Online:** open the live demo link above.
- **Locally (web):** open `index.html` in any browser.
- **Locally (Python):** run `python python/main.py`.

## Team

Team **The Wolves** — AIE111 Artificial Intelligence final project, Alamein International University.
