# ====================================================================

#  Calculator GUI
#  Batsambuu Batbold

# ====================================================================

import tkinter as tk

from PrimeFactorization import *
from Cryptarithm import *
from LagrangeInterpolation import *
from SudokuSolver import *


class Calculator:
    def __init__(self):
        self.mainWin = tk.Tk()
        self.mainWin.title("Unusual Calculator")
        self.mainWin.config(bg="#008080")

        buttonColor = "#ffd700"
        textColor = "#404040"

        text = """
Press one of the buttons below to explore different topics.
You'll see definitions, instructions, and examples for each topic.
"""
        label = tk.Label(self.mainWin, font="Calibri 10", text=text, fg=textColor,
                         bg=buttonColor, bd=5, justify=tk.LEFT, relief=tk.RIDGE, padx=5, pady=5)
        label.grid(row=0, column=0, padx=5, pady=5, sticky='w')

        calculatorFrame = tk.Frame(self.mainWin, bg=buttonColor)
        calculatorFrame.grid(row=1, column=0, padx=5, pady=5)

        primeButton = tk.Button(calculatorFrame, font="Calibri 12", text="Prime Factorization", fg=textColor,
                                bg=buttonColor, bd=5, justify=tk.CENTER, relief=tk.RAISED, width=20, padx=5,
                                pady=5, command=self.primeCallBack)
        primeButton.grid(row=0, column=0)

        cryptaButton = tk.Button(calculatorFrame, font="Calibri 12", text="Cryptarithm", fg=textColor,
                                 bg=buttonColor, bd=5, justify=tk.CENTER, relief=tk.RAISED, width=20, padx=5,
                                 pady=5, command=self.cryptaCallBack)
        cryptaButton.grid(row=0, column=1)

        lagrangeButton = tk.Button(calculatorFrame, font="Calibri 12", text="Lagrange Interpolation", fg=textColor,
                                   bg=buttonColor, bd=5, justify=tk.CENTER, relief=tk.RAISED, width=20, padx=5,
                                   pady=5, command=self.lagrangeCallBack)
        lagrangeButton.grid(row=1, column=0)

        sudokuButton = tk.Button(calculatorFrame, font="Calibri 12", text="Sudoku Solver", fg=textColor,
                                 bg=buttonColor, bd=5, justify=tk.CENTER, relief=tk.RAISED, width=20, padx=5,
                                 pady=5, command=self.sudokuCallBack)
        sudokuButton.grid(row=1, column=1)

        comingSoonButton = tk.Button(calculatorFrame, font="Calibri 12", text="Coming Soon...", fg="#ffffff",
                                     bg="#4b0082", bd=5, justify=tk.CENTER, relief=tk.RAISED, width=20, padx=5,
                                     pady=5)
        comingSoonButton.grid(row=2, column=0)

        exitButton = tk.Button(calculatorFrame, font="Calibri 12", text="Exit", fg="#ffffff",
                               bg="#4b0082", bd=5, justify=tk.CENTER, relief=tk.RAISED, width=20, padx=5,
                               pady=5, command=self.mainWin.destroy)
        exitButton.grid(row=2, column=1)

    def primeCallBack(self):
        primeWin = tk.Toplevel()
        primeWin.title("Prime Factorization")
        primeWin.config(bg="Light Gray")

        backColor = "Light Gray"
        textColor = "Black"

        primeText = """    
Calculator Feature: 
    Find the prime factorization of a number and calculate the total factors of it.
    
Definition:
    Prime factorization is expressing a number as the product of its prime factors.
               
    To find the number of factors for a given number:
        1. Write the number as a product of its prime factors.
        2. Increment the exponents of the prime factors by 1.
        3. Multiply the incremented exponents.
    
    For example, for 24: 2^3 * 3, increment the exponents by 1 (4 and 2), then multiply: 4 * 2 = 8.
    So, 24 has 8 factors.
    
How to Use:
    1. Enter a positive integer.
    2. Press "Enter" button on your keyboard.
    3. View the result.
"""

        primeLabel = tk.Label(primeWin, font="Calibri 12", text=primeText, fg=textColor,
                              bg=backColor, bd=2, justify=tk.LEFT, padx=5,
                              pady=5, anchor='w')
        primeLabel.grid(row=0, column=0, padx=5, sticky='w')

        self.primeEntry = tk.Entry(primeWin, justify=tk.CENTER, relief=tk.RAISED, width=28, font="Calibri 12")
        self.primeEntry.grid(row=1, column=0, padx=5)

        self.primeLabel = tk.Label(primeWin, font="Calibri 12", text="", justify=tk.CENTER,
                                   padx=5, pady=5, height=2,
                                   fg=textColor, bg=backColor)
        self.primeLabel.grid(row=2, column=0, padx=5, pady=5)

        self.quitButton = tk.Button(primeWin, font="Calibri 12", text="Go back", justify=tk.CENTER, relief=tk.RAISED,
                                    width=10,
                                    fg=textColor, bg="white", command=primeWin.destroy)
        self.quitButton.grid(row=3, column=0, padx=5, pady=5)

        self.primeEntry.bind("<Return>", self.primeAction)

    def primeAction(self, Event=None):
        self.primeLabel["text"] = "Calculating..."
        num = self.primeEntry.get()
        if not num.isnumeric():
            self.primeLabel["text"] = "Invalid Entry\n Enter a positive integer"
            self.primeEntry.delete(0, tk.END)
        else:
            num = int(num)
            if num <= 0:
                self.primeLabel["text"] = "Invalid Entry\n Enter a positive integer"
                self.primeEntry.delete(0, tk.END)
            else:
                self.primeLabel["text"] = factors(num)
                self.primeEntry.delete(0, tk.END)

    def cryptaCallBack(self):
        cryptaWin = tk.Toplevel()
        cryptaWin.title("Prime Factorization")
        cryptaWin.config(bg="Light Gray")

        backColor = "Light Gray"
        textColor = "Black"

        cryptaText = """    
Calculator Feature: 
    Solve Cryptarithms

Definition:
    Cryptarithms, also known as alphametics, are mathematical puzzles where numbers are represented by letters or symbols. 
    The goal is to find the unique digits corresponding to each letter to form a valid arithmetic equation. 
    Each letter represents a digit, and no two letters represent the same digit. 
    The challenge is to deduce the correct digit assignments to make the equation true.

    Cryptarithms typically involve addition or multiplication, and the puzzle is solved when a consistent set of digit 
    assignments satisfies all the given constraints, resulting in a valid mathematical expression.

    This calculator is designed to solve cryptarithms with two addends in the form "WORD1 + WORD2 = RESULT," 
    where each WORD represents a distinct word formed by letters and the addition results in a valid sum.

How to Use:
    1. Enter the cryptarithm as a single line without spaces, e.g., "SEND+MORE=MONEY".
    2. Press "Enter" button on your keyboard.
    3. View the solution."""

        cryptaLabel = tk.Label(cryptaWin, font="Calibri 12", text=cryptaText, fg=textColor,
                               bg=backColor, bd=2, justify=tk.LEFT, padx=5,
                               pady=5, anchor='w')
        cryptaLabel.grid(row=0, column=0, padx=5, sticky='w')

        self.cryptaEntry = tk.Entry(cryptaWin, justify=tk.CENTER, relief=tk.RAISED, width=28, font="Calibri 12")
        self.cryptaEntry.grid(row=1, column=0, padx=5)

        self.cryptaLabel = tk.Label(cryptaWin, font="Calibri 12", text="", justify=tk.CENTER,
                                    padx=5, pady=5, height=2,
                                    fg=textColor, bg=backColor)
        self.cryptaLabel.grid(row=2, column=0, padx=5, pady=5)

        self.quitButton = tk.Button(cryptaWin, font="Calibri 12", text="Go back", justify=tk.CENTER, relief=tk.RAISED,
                                    width=10,
                                    fg=textColor, bg="white", command=cryptaWin.destroy)
        self.quitButton.grid(row=3, column=0, padx=5, pady=5)

        self.cryptaEntry.bind("<Return>", self.cryptaAction)

    def cryptaAction(self, Event=None):
        self.cryptaLabel["text"] = "Calculating..."
        puzzle = self.cryptaEntry.get()
        self.cryptaLabel["text"] = crypta(puzzle)

    def lagrangeCallBack(self):
        lagrangeWin = tk.Toplevel()
        lagrangeWin.title("Lagrange Interpolation")
        lagrangeWin.config(bg="Light Gray")

        backColor = "Light Gray"
        textColor = "Black"

        lagrangeText = """    
Calculator Feature: 
    Lagrange Interpolation

Definition:
    Lagrange Interpolation is a method used to construct a polynomial that passes through a set of given points. 
    The resulting polynomial is the minimum-degree polynomial that accurately represents the provided data points.
    
    For example, consider the following data points: (1, 2), (3, 10), (5, 26)
    The resulting polynomial is x^2 + 1.

How to Use:
    1. Enter the set of data points in the format (x0, y0), (x1, y1), ..., (xn, yn)
    2. Press "Enter" button on your keyboard.
    3. View the Lagrange interpolating polynomial.
"""

        lagrangeLabel = tk.Label(lagrangeWin, font="Calibri 12", text=lagrangeText, fg=textColor,
                                 bg=backColor, bd=2, justify=tk.LEFT, padx=5,
                                 pady=5, anchor='w')
        lagrangeLabel.grid(row=0, column=0, padx=5, sticky='w')

        self.lagrangeEntry = tk.Entry(lagrangeWin, justify=tk.CENTER, relief=tk.RAISED, width=28, font="Calibri 12")
        self.lagrangeEntry.grid(row=1, column=0, padx=5)

        self.lagrangeLabel = tk.Label(lagrangeWin, font="Calibri 12", text="", justify=tk.CENTER,
                                      padx=5, pady=5, height=2,
                                      fg=textColor, bg=backColor)
        self.lagrangeLabel.grid(row=2, column=0, padx=5, pady=5)

        self.quitButton = tk.Button(lagrangeWin, font="Calibri 12", text="Go back", justify=tk.CENTER,
                                    relief=tk.RAISED, width=10,
                                    fg=textColor, bg="white", command=lagrangeWin.destroy)
        self.quitButton.grid(row=3, column=0, padx=5, pady=5)

        self.lagrangeEntry.bind("<Return>", self.lagrangeAction)

    def lagrangeAction(self, Event=None):
        self.lagrangeLabel["text"] = "Calculating..."
        givenPoints = self.lagrangeEntry.get()
        self.lagrangeLabel["text"] = lagrange(givenPoints)

    def sudokuCallBack(self):
        sudokuWin = tk.Toplevel()
        sudokuWin.title("Sudoku Solver")
        sudokuWin.config(bg="Light Gray")

        backColor = "Light Gray"
        textColor = "Black"

        sudokuText = """    
Calculator Feature: 
    Sudoku Solver
    
Definition:
    Sudoku is a logic-based combinatorial number-placement puzzle. The objective is to fill a 9x9 grid
    with digits so that each column, each row, and each of the nine 3x3 subgrids that compose the grid 
    contain all of the digits from 1 to 9. The puzzle setter provides a partially completed grid.
    
How to Use:
    1. Enter the initial numbers in the provided 9x9 grid.
    2. Press "Enter" button on your keyboard.
    3. View the solved Sudoku grid."""

        sudokuLabel = tk.Label(sudokuWin, font="Calibri 12", text=sudokuText, fg=textColor,
                               bg=backColor, bd=2, justify=tk.LEFT, padx=5,
                               pady=5, anchor='w')
        sudokuLabel.grid(row=0, column=0, padx=5, sticky='w', columnspan=2)

        self.sudokuEntryFrame = tk.Frame(sudokuWin, bg="white")
        self.sudokuEntryFrame.grid(row=1, column=0, padx=5, pady=5)

        self.sudokuEntry = []
        for i in range(9):
            self.sudokuEntry.append([])
            for j in range(9):
                self.sudokuEntry[i].append("")
                sudokuGridEntry = tk.Entry(self.sudokuEntryFrame, justify=tk.CENTER, relief=tk.RAISED, width=3,
                                           font="Calibri 12", )
                sudokuGridEntry.grid(row=i, column=j)
                self.sudokuEntry[i][j] = sudokuGridEntry

        self.sudokuLabelFrame = tk.Frame(sudokuWin, bg="white")
        self.sudokuLabelFrame.grid(row=1, column=1, padx=5, pady=5)

        self.sudokuLabel = []
        for i in range(9):
            self.sudokuLabel.append([])
            for j in range(9):
                self.sudokuLabel[i].append("")
                sudokuGridLabel = tk.Label(self.sudokuLabelFrame, justify=tk.CENTER, relief=tk.RAISED, width=3,
                                           font="Calibri 12", height=1, text="")
                sudokuGridLabel.grid(row=i, column=j)
                self.sudokuLabel[i][j] = sudokuGridLabel

        self.warningLabel = tk.Label(sudokuWin, font="Calibri 12", text="", justify=tk.CENTER,
                                     padx=5, pady=5, height=2,
                                     fg=textColor, bg=backColor)
        self.warningLabel.grid(row=2, column=0, padx=5, pady=5, columnspan=2)

        self.quitButton = tk.Button(sudokuWin, font="Calibri 12", text="Go back", justify=tk.CENTER,
                                    relief=tk.RAISED, width=10,
                                    fg=textColor, bg="white", command=sudokuWin.destroy)
        self.quitButton.grid(row=3, column=0, padx=5, pady=5, columnspan=2)

        for i in range(9):
            for j in range(9):
                self.sudokuEntry[i][j].bind("<Return>", self.sudokuAction)

    def sudokuAction(self, Event=None):
        self.warningLabel["text"] = ""
        sudokuList = []
        for i in range(9):
            sudokuList.append([])
            for j in range(9):
                sudokuList[i].append("")
                item = self.sudokuEntry[i][j].get()
                if item == "":
                    sudokuList[i][j] = 0
                elif not item.isnumeric():
                    self.warningLabel[
                        "text"] = "Invalid Entry, Please make sure you didn't enter any letter in each cell"
                    break
                elif int(item) < 0 or int(item) > 9:
                    self.warningLabel[
                        "text"] = "Invalid Entry, Please make sure you entered a number between 1 and 9 in each cell"
                    break
                else:
                    sudokuList[i][j] = int(item)
        if solveSudoku(sudokuList):
            for i in range(9):
                for j in range(9):
                    self.sudokuLabel[i][j]["text"] = sudokuList[i][j]
            self.warningLabel["text"] = "Solved"
        if not solveSudoku(sudokuList):
            self.warningLabel["text"] = "No solution found."

    def run(self):
        self.mainWin.mainloop()


cal = Calculator()
cal.run()
