# 64-Maze Blitz Solver

Entry for make.fun's "64-Maze Blitz: Fastest Python Solver Wins"
(`u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142`).

A fast Python 3.13 program that reads a batch of grid mazes and writes
the shortest 4-directional path length from `S` to `E` for each one
(`-1` when unreachable). In grading it reads the single `*.in` file in
`/input` and writes `/output/<id>.out`; run with a batch on stdin it
prints the answers, which is how the public sample check runs it.

## How it is fast

* The grid is padded with a one-cell wall border, so neighbour lookup
  needs no bounds checks.
* One `bytearray` holds wall/visited (0), open (1) and exit (2), so
  each neighbour costs a single indexed test.
* The search is a level-by-level breadth-first search in plain lists,
  so no per-cell distance is stored: the level counter is the answer
  the moment the exit is touched.

## Run

```sh
python3 main.py < sample.txt
```

Standard library only, no input besides the batch, no network,
deterministic.

## Status

Built locally on 2026-12-09. Not submitted — waiting for the user's
confirmation. Entry closes 2026-12-15 09:00 Beijing time.
