import numpy as np
import scipy
import matplotlib.pyplot as plt

def parabola(x):
    """
    
    funzione parabola
    f(x) = (3/1000)x^2
    """
    
    y = np.zeros(len(x))
    y = (3/1000)*(np.power(x, 2))
    return y

s = 100000
xrnd_hm = np.random.uniform(low = 0, high = 10, size = s)
yrnd_hm = np.random.uniform(low = 0, high = 0.3, size = s)

mask = yrnd_hm <= parabola(xrnd_hm)
plt.hist(xrnd_hm[mask], bins = 100, range = (0, 10), color = "darkorange")
plt.xlabel("Valori estratti con metodo Hit or Miss")
plt.ylabel("Valori estratti per bin")
plt.title("Distribuzione di probabilità con metodo Hit or Miss")
plt.show()

#-----------------------------------------------------------------------------------------------------------------


def cum_par(x):
    """
    funzione cumolativa per la parabola
    C(x) = x^3/1000
    """
    y = np.zeros(len(x))
    y = (np.power(x, 3))/1000
    return y

def invcum_par(z):
    """
    funzione cumolativa inversa per la parabola
    x = C^-1(z) = (1000z)^(1/3)
    """
    x = np.zeros(len(z))
    x = np.power(1000*z, 1/3)
    return x

zrnd_cm = np.random.random(s)
xrnd_cm = invcum_par(zrnd_cm)

plt.hist(xrnd_cm, bins = 100, range = (0, 10), color = "darkorange")
plt.xlabel("Valori estratti con cumolativa inversa")
plt.ylabel("Valori estratti per bin")
plt.title("Distribuzione di probabilità con funzione cumolativa")
plt.show()














