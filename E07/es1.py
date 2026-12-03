import numpy as np
from scipy import integrate

def T_sp(m, k, L, x_L):
    """
    Funzione che calcola il periodo delle oscillazioni della particella, utilizzando l'integrazione con il metodo Cavalieri-Simpson

    m: massa della particella
    k: coefficiente del potenziale
    L: massima elongazione
    x_L: intervallo di integrazione
    """
    n = 4
    f = 1/np.sqrt((k)*np.power(L, n) - (k)*np.power(x_L, n))
    I = np.sqrt(8*m)*integrate.simpson(f, x_L)
    return I
m = 10
k = 1
L = 20
x_L = np.linspace(0, L - 1e-4, 50000)
t_tot = T_sp(m, k, L, x_L)
print(t_tot)



    
 


