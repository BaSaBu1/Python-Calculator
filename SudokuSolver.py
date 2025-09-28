# ====================================================================

#  Calculator Feature: Sudoku Solver
#  Batsambuu Batbold

# ====================================================================

"""
1. check row, column and 3x3
2. recursion
3. text
"""


def check(sudoku, row, col, num):
    """
    check if it is possible to put num at (row, col) of sudoku grid
    """
    for i in range(9):
        if sudoku[row][i] == num and i != col:
            return False
    for i in range(9):
        if sudoku[i][col] == num and i != row:
            return False
    startRow = 3 * (row // 3)
    startColumn = 3 * (col // 3)
    for i in range(3):
        for j in range(3):
            if sudoku[startRow + i][startColumn + j] == num and startRow + i != row and startColumn + j != col:
                return False
    return True


def solveSudoku(sudoku, row=0, col=0):
    """
    solves the sudoku
    """
    if row == 8 and col == 9:
        return True
    elif col == 9:
        return solveSudoku(sudoku, row + 1, 0)
    elif sudoku[row][col] > 0:
        if check(sudoku, row, col, sudoku[row][col]):
            return solveSudoku(sudoku, row, col + 1)
        else:
            return False
    else:
        for num in range(1, 10):
            if check(sudoku, row, col, num):
                sudoku[row][col] = num
                if solveSudoku(sudoku, row, col + 1):
                    return True
                else:
                    sudoku[row][col] = 0
        return False
