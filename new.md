# Iterative Deepening Depth-First Search (IDDFS) for Grid Pathfinding

## Overview
This Python program finds a path from a start cell to a target cell in a 2D grid using **Iterative Deepening Depth-First Search (IDDFS)**. The program moves in four directions (up, down, left, right) and avoids walls (`1`). It gradually increases the search depth until the goal is found or a maximum depth limit is reached. The traversal path is printed if found, otherwise a message indicates no path exists within the depth limit.

## Input
The program reads input from a file named `input.txt` in the following format:

R C
<row 1>
<row 2>
<row R>
sr sc
tr tc


- 'R' and 'C': number of rows and columns  
- Grid cells: '0' = empty, '1' = wall  
- 'sr sc': start cell coordinates  
- 'tr tc': target cell coordinates  

### Example
4 4
0 0 0 0
1 1 0 1
0 0 0 0
0 1 1 0
0 0
3 3


## Output
- If a path is found within the depth limit:

Goal Found at depth <depth> using IDDFS
Traversal Order: [(r1,c1), (r2,c2), ..., (tr,tc)]

- If no path is found within the depth limit:
Path not found within depth limit <max_limit> using IDDFS


## Usage
1. Prepare `input.txt` with the grid and start/target positions.  
2. Run the Python script:
python iddfs.py
