# ====================================================================

#  Calculator Feature: Cryptarithm
#  Batsambuu Batbold

# ====================================================================

"""
1. Seperate words, a + b = c -> [a, b, c]
2. How many different letters? Can't be more than 10
3. Function for writing words in the base 10 (a * 10^b + b * 10^c)
4. For loop (Leading letter can't be 0)
"""

import itertools


def splitParts(puzzle):
    """
    Seperates the components of the puzzle into three words
    """
    operations = "+"
    addends = []
    words = puzzle.split("=")
    addends.append(words[-1])
    for i in words[0]:
        if i in operations:
            addends = addends + words[0].split(i)
    if len(addends) != 3 or puzzle == words[0]:
        return False
    else:
        return addends


def makeLetters(parts):
    """
    Makes the list of all the letters in the puzzle
    """
    letters = []
    longText = ''
    for i in parts:
        longText = longText + i
    for char in longText:
        if char in letters:
            continue
        else:
            letters.append(char)
    return letters


def makeNumber(word, case):
    """
    Finds the corresponding integer for the given word with the help of case dictionary,
    For example, if the case dictionary {"a": 1, "b": 2, "c": 3} given, the corresponding integer for "bbc" would be 223
    """
    txt = ""
    for char in word:
        txt = txt + str(case[char])
    return int(txt)


def solveCrypta(puzzle):
    """
    Checks all possibilities to solve the puzzle
    """
    solutions = []
    addends = splitParts(puzzle)
    letters = makeLetters(addends)
    for i in itertools.permutations(range(10), len(letters)):
        case = dict(zip(letters, list(i)))
        if all(case[part[0]] > 0 for part in addends):
            if makeNumber(addends[0], case) == makeNumber(addends[1], case) + makeNumber(addends[2], case):
                solutions.append(
                    [makeNumber(addends[1], case), makeNumber(addends[2], case), makeNumber(addends[0], case)])
    text = ""
    for sol in solutions:
        text = text + f"{sol[0]}+{sol[1]}={sol[2]}, "
    return text


def crypta(puzzle):
    """
    Writes the text for GUI
    """
    text = ''
    if not splitParts(puzzle):
        text = """Please make sure you have "+" or "=" in your puzzle"""
    elif len(makeLetters(splitParts(puzzle))) > 10:
        text = "Too many different letters, can't be solved"
    else:
        text = f"The all possible solution(s) for your cryparithm puzzle: {solveCrypta(puzzle)}"
    return text.strip(", ")
