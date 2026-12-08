# Tic-Tac-Toe Software Model

A graphical Tic-Tac-Toe mini project built with Python Tkinter and a 3 x 3 two-dimensional array.

## Features
- Graphical user interface
- Two-player mode (X vs O)
- Human vs Computer mode
- Computer strategy: win, block, centre, corner, then available cell
- 2D array initialization, validation, insertion, search, winner check, draw check and reset
- Instructions and exit controls

## Requirements
- Python 3.8+
- Tkinter (included with most standard Python installations)
- No third-party packages

## Run
```bash
python gui_tic_tac_toe.py
```

## Data structure
The board is a nested list containing 3 rows and 3 columns. Each position is accessed using `board[row][column]`.

## Project files
- `gui_tic_tac_toe.py` – graphical application
- `README.md` – setup and project information
- `test_cases.md` – suggested test cases
