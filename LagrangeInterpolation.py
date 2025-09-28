# ====================================================================

#  Calculator Feature: Lagrange Interpolation
#  Batsambuu Batbold

# ====================================================================

"""
1. adding polynomials
2. multiplying polynomials (maybe, use recursion)
3. take input and make one list for x values, and another for corresponding y
4. interpolating
5. text
"""

"""
I assign dictionaries to polynomials: power of a term as its key and a coefficient as its value. 
For example, {2: 1, 1: 6, 0: 34} is equivalent to x^2 + 6x + 34
"""


def addPoly(x, y):
    """
    Takes two polys in forms of dictionaries, and add them.
    """
    sumPoly = {}
    for i in x:
        if i in sumPoly:
            sumPoly[i] += x[i]
        else:
            sumPoly[i] = x[i]
    for i in y:
        if i in sumPoly:
            sumPoly[i] += y[i]
        else:
            sumPoly[i] = y[i]
    return sumPoly


def multiplyPoly(x, y):
    """
    Takes two polys in forms of dictionaries, and multiply them.
    """
    multiPoly = {}
    for i in x:
        for j in y:
            if i + j in multiPoly:
                multiPoly[i + j] += x[i] * y[j]
            else:
                multiPoly[i + j] = x[i] * y[j]
    return multiPoly


def makeList(text):
    """
    Takes sets of points in the form of a string, and separate them into two lists - one for x, and one for y values.
    Example, (1, 3), (2,4) -> [1, 2], [3, 4]
    """
    xValues = []
    yValues = []
    text = text.replace("(", "")
    text = text.replace(")", "")
    allValues = text.split(",")
    for i in range(len(allValues)):
        allValues[i] = allValues[i].strip(" ")
        if not allValues[i].isnumeric():
            return False
        if i % 2 == 0:
            xValues.append(int(allValues[i]))
        else:
            yValues.append(int(allValues[i]))
    if len(xValues) != len(yValues):
        return False
    return xValues, yValues


def numerator(xValues):
    """
    Calculates the numerator parts of lagrange interpolation
    """
    polys = []
    numerators = []
    for i in range(len(xValues)):
        dic = {1: 1, 0: -xValues[i]}
        polys.append(dic)
    for i in range(len(polys)):
        itemNum = {0: 1}
        for j in range(len(polys)):
            if i != j:
                itemNum = multiplyPoly(itemNum, polys[j])
        numerators.append(itemNum)
    return numerators


def denominator(xValues):
    """
    Calculates the denominator parts of lagrange interpolation
    """
    denominators = []
    for i in range(len(xValues)):
        itemDen = 1
        for j in range(len(xValues)):
            if i != j:
                itemDen = itemDen * (xValues[i] - xValues[j])
        denominators.append(itemDen)
    return denominators


def solveLagrange(xValues, yValues):
    """
    Calculates the lagrange interpolating polynomials
    """
    numerators = numerator(xValues)
    denominators = denominator(xValues)
    answer = {0: 0}
    for i in range(len(xValues)):
        coef = {0: yValues[i] / denominators[i]}
        answer = addPoly(answer, multiplyPoly(coef, numerators[i]))
    return answer


def lagrange(inputText):
    """
    Writes the text for GUI
    """
    text = ""
    if not makeList(inputText):
        text = "Invalid Entry, please make sure you have commas separating each set of points"
    else:
        text = "P(x) = "
        xValues, yValues = makeList(inputText)
        dicPoly = solveLagrange(xValues, yValues)
        powers = list(dicPoly.keys())
        powers.sort(reverse=1)
        sortedPower = {i: dicPoly[i] for i in powers}
        for x, y in sortedPower.items():
            if y == 0 or round(y, 10) == 0:
                text = text
            elif round(y, 5) == 1:
                if x == 1:
                    text = text + "x + "
                elif x == 0:
                    text = text + "1 + "
                else:
                    text = text + f"x^{x} + "
            elif round(y, 5) == int(y):
                if x == 1:
                    text = text + f"{int(y)}x + "
                elif x == 0:
                    text = text + f"{int(y)} + "
                else:
                    text = text + f"{int(y)}x^{x} + "
            else:
                if x == 1:
                    text = text + f"{round(y, 5)}x + "
                elif x == 0:
                    text = text + f"{round(y, 5)} + "
                else:
                    text = text + f"{round(y, 5)}x^{x} + "

    return text.strip("+ ")
