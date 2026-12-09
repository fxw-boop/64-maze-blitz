#!/usr/bin/env python3
"""Fast exact shortest-path solver for batches of grid mazes.

Reads one batch (first line T, then T mazes of `R C` plus R rows of
`.`, `#`, `S`, `E`) and writes one line per maze: the fewest
4-directional steps from S to E, or -1 when E cannot be reached.

Two ways to run, both supported:

* grading mode: the single ``*.in`` file in the input directory is
  read and the answers are written to ``<id>.out`` in the output
  directory.  The directories come from ``MAKEFUN_INPUT_DIR`` and
  ``MAKEFUN_OUTPUT_DIR`` when set (the grader sets them to ``/input``
  and ``/output`` in a container, and to its own directories on other
  drivers); otherwise ``/input`` and ``/output`` are used;
* sample mode: the batch is read from standard input and the answers
  are printed, which is how the public sample check runs it.

Speed notes (the whole run must fit in 0.75 s, interpreter start
included, on up to 250,000 cells per hidden test):

* the grid is padded with a one-cell wall border, so neighbour lookup
  needs no bounds checks at all;
* one ``bytearray`` holds everything: 0 = wall or already visited,
  1 = open, 2 = exit, so each neighbour costs a single indexed test;
* the search is a level-by-level breadth-first search kept in plain
  lists, so no per-cell distance is ever stored: the level counter
  is the answer the moment the exit is touched.
"""

import os
import sys

# Padded-grid cell codes: '#' -> 0, '.' and 'S' -> 1, 'E' -> 2.
_TABLE = bytes.maketrans(b"#.SE", bytes((0, 1, 1, 2)))


def solve_one(rows, nrows, ncols):
    """Shortest S -> E distance in one maze, or -1 if unreachable."""
    width = ncols + 2
    # Padded grid: wall border top and bottom, '#' on both sides of
    # every row.  Neighbours of any inner cell are then always inside
    # the array, and a wall cell simply never opens.
    grid = bytearray(b"#" * width)
    for row in rows:
        grid += b"#" + row + b"#"
    grid += b"#" * width
    start = grid.find(b"S")
    goal = grid.find(b"E")
    state = grid.translate(_TABLE)

    state[start] = 0
    frontier = [start]
    dist = 0
    while frontier:
        dist += 1
        nxt = []
        append = nxt.append
        for u in frontier:
            v = u - 1
            t = state[v]
            if t == 1:
                state[v] = 0
                append(v)
            elif t == 2:
                return dist
            v = u + 1
            t = state[v]
            if t == 1:
                state[v] = 0
                append(v)
            elif t == 2:
                return dist
            v = u - width
            t = state[v]
            if t == 1:
                state[v] = 0
                append(v)
            elif t == 2:
                return dist
            v = u + width
            t = state[v]
            if t == 1:
                state[v] = 0
                append(v)
            elif t == 2:
                return dist
        frontier = nxt
    return -1


def solve_all(data):
    """Solve every maze in one batch; `data` is the raw input bytes."""
    toks = data.split()
    if not toks:
        return []
    count = int(toks[0])
    pos = 1
    out = []
    for _ in range(count):
        nrows = int(toks[pos])
        ncols = int(toks[pos + 1])
        pos += 2
        out.append(solve_one(toks[pos:pos + nrows], nrows, ncols))
        pos += nrows
    return out


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    try:
        names = os.listdir(input_dir)
    except OSError:
        pass
    if names:
        # Grading mode: the input directory holds exactly one <id>.in.
        name = names[0]
        with open(input_dir + "/" + name, "rb") as fh:
            data = fh.read()
        stem = name[:-3] if name.endswith(".in") else name
        dest = output_dir + "/" + stem + ".out"
    else:
        # Sample mode: batch on stdin, answers on stdout.
        data = sys.stdin.buffer.read()
        dest = None
    text = "".join("%d\n" % a for a in solve_all(data))
    if dest is None:
        sys.stdout.write(text)
    else:
        os.makedirs(output_dir, exist_ok=True)
        with open(dest, "w", encoding="ascii", newline="\n") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
