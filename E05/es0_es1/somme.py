import numpy as np

def somma_N(n):
    sum = 0
    for i in range(1, n+1):
        sum = sum + i
    return sum

def somma_root(m):
    sum = 0
    for i in range(1, m+1):
        sum = sum + np.sqrt(i)
    return sum

def somma_e_prodotti(k):
    sum = 0
    fact = 1
    for i in range(1, k+1):
        sum = sum + i
        fact = fact*i
    return sum, fact

def somma_alfa(j, alfa = 1):
    sum = 0
    for i in range(1, j+1):
        sum = sum + np.power(i, alfa)
    return sum




