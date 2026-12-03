import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

dati_osc = pd.read_csv("oscilloscope.csv")
t = dati_osc["time"].to_numpy()
ch1 = dati_osc["signal1"].to_numpy()
ch2 = dati_osc["signal2"].to_numpy()

def center_deriv(x, y, n):
    """
    Funzione che implementa il calcolo della derivata centrale per un set di dati

    x: ascisse
    y: ordinate
    n: larghezza campionamento dati

    return: restituisce la derivata calcolata
    """
    dy = y[n:] - y[:-n]
    dx = x[n:] - x[:-n]
    for i in range(int(n/2)):
        dy = np.append(y[n-i-1] - y[0], dy)
        dy = np.append(dy, y[-1] - y[-(n-i)])

        dx = np.append(x[n-i-1] - x[0], dx)
        dx = np.append(dx, x[-1] - x[-(n-i)])

    return dy/dx
h = 6
d_ch1 = center_deriv(t, ch1, h)
d_ch2 = center_deriv(t, ch2, h)

plt.plot(t, ch1, color = "royalblue", label = "segnale1")
plt.plot(t, d_ch1, color = "slategrey", label = "derivata segnale1")
plt.xlabel("tempo[s]")
plt.ylabel("segnale[V]")
plt.legend()
plt.show()
