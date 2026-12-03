import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy import optimize

#estrazione dati per file
data = pd.read_csv("Jpsimumu.csv")
E1 = data["E1"]
E2 = data["E2"]
px1 = data["px1"]
py1 = data["py1"]
pz1 = data["pz1"]
px2 = data["px2"]
py2 = data["py2"]
pz2 = data["pz2"]

m_inv = np.sqrt(np.power(E1+E2, 2) - np.power(px1+px2, 2) - np.power(py1+py2, 2) - np.power(pz1+pz2, 2))

#istogramma massa invariante
plt.hist(m_inv, bins = 100, color = "gold", range = (min(m_inv), max(m_inv)))
plt.xlabel("Massa Invariante per Decadimento")
plt.ylabel("Eventi")
plt.savefig("istogramma_generale.png")
plt.show()

#grafico localizzato nel massimo 
b = 300
m_inv_max = m_inv.loc[(m_inv >= 2.7) & (m_inv <= 3.5)]
n_loc, bins_loc, p2 = plt.hist(m_inv_max, bins = b, color = "darkorange", range = (min(m_inv_max), max(m_inv_max)))
plt.xlabel("Massa Invariante per Decadimento")
plt.ylabel("Eventi")
plt.savefig("istogramma_localizzato.png")
plt.show()

xdata_loc = (bins_loc[:-1] + bins_loc[1:])/2
ydata_loc = n_loc
sigma_y = np.sqrt(ydata_loc)

#chi quadro per fit
def chi_quadro(yi, fi, syi, N, c):
    """
    Funzione che restituisce il chiquadro ridotto
    yi: dati sperimentali
    fi: fit
    syi: sigma per le yi
    N: numero di bin utilizzati
    c: numero di parametri per il fit
    """
    sum = 0
    for yj, fj, syj in zip(yi, fi, syi):
        sum = sum + np.power((yj - fj)/syj, 2)
    return sum/(N-c)

#fit con guassiana del primo tipo
def f_exp1(x, A, m, q, p1, p0): # q: sigma per la gaussiana
    """
    Funzione che definisce un esponenziale + polinomio
    """
    return A*np.exp(-(np.power((x-m)/q, 2))/2) + p1*x + p0

pstart1 = [300, 3.1, 0.01, 0, 25]
p1, p1_cov = optimize.curve_fit(f_exp1, xdata_loc, ydata_loc, sigma = sigma_y, absolute_sigma = True, p0 = pstart1)
fit_gauss1 = f_exp1(xdata_loc, p1[0], p1[1], p1[2], p1[3], p1[4])
scarto1 = ydata_loc - fit_gauss1

fig, ax = plt.subplots(3, 1, figsize= (8, 6))
ax[0].plot(xdata_loc, fit_gauss1, color = "darkorange")
ax[0].errorbar(xdata_loc, ydata_loc, yerr = sigma_y, fmt = "o", color = "royalblue")
ax[1].errorbar(xdata_loc, scarto1, yerr = sigma_y, fmt = "o", color = "royalblue")
ax[2].errorbar(xdata_loc, scarto1/sigma_y, yerr = 1, fmt = "o", color = "royalblue")

ax[0].set_title("Grafico fit1 con dati")
ax[1].set_title("Grafico dati-fit1")
ax[2].set_title("Grafico (dati-fit1)/yerr")

ax[0].set_xlabel("Masse Invarianti")
ax[0].set_ylabel("Eventi")
ax[1].set_xlabel("Masse Invarianti")
ax[1].set_ylabel("Dati-Fit1")
ax[2].set_xlabel("Masse Invarianti")
ax[2].set_ylabel("(Dati-Fit1)/sigma_y")

plt.savefig("grafici_fit1.png")
plt.show()
print("I parametri del primo fit sono: A: {}:, m: {}:, sigma: {}:, p1: {}:, p0: {}".format(p1[0], p1[1], p1[2], p1[3], p1[4]))

X1_rid = chi_quadro(ydata_loc, fit_gauss1, sigma_y, b, len(p1))
print("Chi Quadro ridotto per il primo fit: ", X1_rid)

#fit con gaussiana del secondo tipo
def f_exp2(x, A1, A2, m, q1, q2, p1, p0): # q1: sigma per la gaussiana 1, q2: sigma per la gaussiana 2
    """
    Funzione che definisce un esponenziale + esponenziale + polinomio
    """
    return A1*np.exp(-(np.power((x-m)/q1, 2))/2) + A2*np.exp(-(np.power((x-m)/q2, 2))/2) + p1*x + p0

pstart2 = [210, 90, 3.1, 0.01, 0.03, 0, 25]#A1 circa 70% di A, A2 circa 30% di A, sigma1 circa sigma, simga2 circa 3sigma
p2, p2_cov = optimize.curve_fit(f_exp2, xdata_loc, ydata_loc, sigma = sigma_y, absolute_sigma = True, p0 = pstart2)
fit_gauss2 = f_exp2(xdata_loc, p2[0], p2[1], p2[2], p2[3], p2[4], p2[5], p2[6])
scarto2 = ydata_loc - fit_gauss2

fig, ax = plt.subplots(3, 1, figsize= (8, 6))
ax[0].plot(xdata_loc, fit_gauss2, color = "red")
ax[0].errorbar(xdata_loc, ydata_loc, yerr = sigma_y, fmt = "o", color = "green")
ax[1].errorbar(xdata_loc, scarto1, yerr = sigma_y, fmt = "o", color = "green")
ax[2].errorbar(xdata_loc, scarto1/sigma_y, yerr = 1, fmt = "o", color = "green")

ax[0].set_title("Grafico fit2 con dati")
ax[1].set_title("Grafico dati-fit2")
ax[2].set_title("Grafico (dati-fit2)/yerr")

ax[0].set_xlabel("Masse Invarianti")
ax[0].set_ylabel("Eventi")
ax[1].set_xlabel("Masse Invarianti")
ax[1].set_ylabel("Dati-Fit2")
ax[2].set_xlabel("Masse Invarianti")
ax[2].set_ylabel("(Dati-Fit2)/sigma_y")

plt.savefig("grafici_fit2.png")
plt.show()
print("I parametri del secondo fit sono: A1: {}:, A2: {}:, m: {}:, sigma1: {}:, sigma2: {}:, p1: {}:, p0: {}".format(p2[0], p2[1], p2[2], p2[3], p2[4], p2[5], p2[6]))

X2_rid = chi_quadro(ydata_loc, fit_gauss2, sigma_y, b, len(p2))
print("Chi Quadro ridotto per il secondo fit: ", X2_rid)











