import numpy as np
import matplotlib.pyplot as plt
from scipy import integrate

m = 0.5 #kg
k = 3 #N/m
c_visc = 0.5 #Ns/m
gamma = c_visc/2*m
w0 = np.sqrt(k/m)
w = 1 #rad/s

def F(t, wf):
    return 2*np.sin(wf*t)


def drdt_molla(r, t, g, o, u, f):
    """
    funzione che restituisce le derivate dell'equazione differenziale

    parametri:
    r = (x, y = dx/dt)
    t: tempo
    g = C/2m (parametro gamma)
    o = w0
    w: pulsazione

    return:
    restituisce l'array con le derivate
    """

    dxdt = r[1]
    dydt = -2*g*r[1] - o**2*r[0] + f(t, u)/m
    drdt = [dxdt, dydt]
    return drdt

time = np.linspace(0, 130, 1000)
r0 = [0, 0]
rsol = integrate.odeint(drdt_molla, r0, time, args = (gamma, w0, w, F))

#esclusione fase transitoria
mask = time >= 30
time_osc = time[mask]
rsol_osc = rsol[mask]
ft_osc = F(time_osc, w)

#grafico F(t), x(t), v(t)
fig, ax = plt.subplots(2, 1, figsize = (9, 6), gridspec_kw = {'height_ratios': [3, 9]}, sharex = True)

ax[0].set_title('F(t)')
ax[0].plot(time_osc, ft_osc, color = 'red', label = r'$F(t)$')
ax[0].set_xlabel('t[s]')
ax[0].set_ylabel('F[N]')
ax[0].axhline(0, color = 'slategrey', linestyle = '-', linewidth = 0.8, alpha = 0.7)
ax[0].grid(True)
ax[0].tick_params(labelbottom = True)

ax[1].set_title('x(t) e v(t)')
ax[1].plot(time_osc, rsol_osc[:, 0], color = 'darkorange', label = r'$x(t)$')
ax[1].plot(time_osc, rsol_osc[:, 1], color = 'royalblue', label = r'$v(t)$')
ax[1].set_xlabel('t[s]')
ax[1].axhline(0, color = 'slategrey', linestyle = '-', linewidth = 0.8, alpha = 0.7)
ax[1].grid(True)
ax[1].legend(fontsize = 12, frameon = False)
plt.show()

f0 = 2 #ampiezza massima forza applicata
wr = np.sqrt(w0**2 - gamma**2) #pulsazione di risonanza
colors = ['royalblue', 'purple', 'green', 'red']

#condizione di risonanza per w2
omega =  np.linspace(0.5, 2*wr, 4)
rw2_0 = integrate.odeint(drdt_molla, r0, time, args = (gamma, w0, omega[0], F))
rw2_1 = integrate.odeint(drdt_molla, r0, time, args = (gamma, w0, omega[1], F))
rw2_2 = integrate.odeint(drdt_molla, r0, time, args = (gamma, w0, omega[2], F))
rw2_3 = integrate.odeint(drdt_molla, r0, time, args = (gamma, w0, omega[3], F))
rwr = integrate.odeint(drdt_molla, r0, time, args = (gamma, w0, wr, F))
rsol_0 = rw2_0[mask]
rsol_1 = rw2_1[mask]
rsol_2 = rw2_2[mask]
rsol_3 = rw2_3[mask]
rsol_r = rwr[mask]
r_w2 = {0:rsol_0, 1:rsol_1, 2:rsol_2, 3:rsol_3}

for i in range(len(r_w2)):
    plt.plot(time_osc, r_w2[i][:, 0], color = colors[i], label = f'$omega_{{{i}}}$')
plt.plot(time_osc, rsol_r[:, 0], color = 'gold', label = r'$wr$')

plt.xlabel('t[s]')
plt.ylabel('ampiezza oscillazioni')
plt.legend(fontsize = 12, frameon = False)
plt.grid(True)
plt.show()







