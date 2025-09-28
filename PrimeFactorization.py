# ====================================================================

#  Calculator Feature: Prime Factorization
#  Batsambuu Batbold

# ====================================================================

import math


def ifPrime(num):
    """
    Checks whether the given number is prime or not
    """
    if num == 1:
        return False
    else:
        sqrt = math.sqrt(num)
        for i in range(2, int(sqrt) + 1):
            if num % i == 0 and ifPrime(i):
                return False
        return True


def primeFactors(num):
    """
    Returns the prime factorizaiton of the given number in a form of a dictionary.
    Prime factors as keys and power of them as values.
    """
    if num == 1:
        return None
    elif ifPrime(num):
        return {num: 1}
    else:
        sqrt = math.sqrt(num)
        for i in range(2, int(sqrt) + 1):
            if num % i == 0 and ifPrime(i):
                copyList = primeFactors(int(num / i)).copy()
                if i in copyList:
                    copyList[i] += 1
                else:
                    copyList[i] = 1
                return copyList


def numberOfFactors(num):
    """
    finds the total number of factors of the given number
    """
    factors = 1
    pFacs = primeFactors(num)
    for i in pFacs.values():
        factors = factors * (i + 1)
    return factors


def factors(num):
    """
    writes the text for GUI
    """
    primeDict = primeFactors(num)
    text = ""
    for primeNumbers, powers in primeDict.items():
        text = text + f"{primeNumbers}^{powers} * "
    text = text[:-2]
    text = f"The prime factorization of {num} is {num} = {text}\n and {num} has {numberOfFactors(num)} factors."
    return text
