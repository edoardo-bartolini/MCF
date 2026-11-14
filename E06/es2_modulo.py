import numpy as np
import scipy
import matplotlib.pyplot as plt

def random_walk2D(s, N):
    """
    funzione random walk per il caso 2D
    s: lunghezza prestabilita del passo (costante)
    N: numero di passi 
    delta x, delta y: array con lo spostamento rispetto all'asse X e all'asse Y    
    """
    delta_x = np.array([0])
    delta_y = np.array([0])
    px = 0
    py = 0
    phi = np.random.uniform(0, 2*np.pi, N)
    for i in phi:
        px = px + s*np.cos(i)
        py = py + s*np.sin(i)
        delta_x = np.append(delta_x, px)
        delta_y = np.append(delta_y, py)
        delta_tot = [delta_x, delta_y]
    return delta_tot







    