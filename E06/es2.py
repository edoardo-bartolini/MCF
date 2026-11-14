import sys
import numpy as np
import scipy
import matplotlib.pyplot as plt
sys.path.append("/home/edobar/MCF/MCF/E06")
import es2_modulo

N = 1000
rwk1 = es2_modulo.random_walk2D(1, N)
rwk2 = es2_modulo.random_walk2D(1, N)
rwk3 = es2_modulo.random_walk2D(1, N)
rwk4 = es2_modulo.random_walk2D(1, N)
rwk5 = es2_modulo.random_walk2D(1, N)
plt.plot(rwk1[0], rwk1[1], color = "darkorange")
plt.plot(rwk2[0], rwk2[1], color = "royalblue")
plt.plot(rwk3[0], rwk3[1], color = "green")
plt.plot(rwk4[0], rwk4[1], color = "yellow")
plt.plot(rwk5[0], rwk5[1], color = "red")
plt.xlabel(r'$\Delta x$')
plt.ylabel(r'$\Delta y$')
plt.show()

rwks1 = np.sqrt(np.power(rwk1[0], 2) + np.power(rwk1[1], 2))
rwks2 = np.sqrt(np.power(rwk2[0], 2) + np.power(rwk2[1], 2))
rwks3 = np.sqrt(np.power(rwk3[0], 2) + np.power(rwk3[1], 2))
rwks4 = np.sqrt(np.power(rwk4[0], 2) + np.power(rwk4[1], 2))
rwks5 = np.sqrt(np.power(rwk5[0], 2) + np.power(rwk5[1], 2))

fig, ax = plt.subplots(1, 2, figsize = (12, 6))
ax[0].plot(rwk1[0], rwk1[1])
ax[0].plot(rwk2[0], rwk2[1])
ax[0].plot(rwk3[0], rwk3[1])
ax[0].plot(rwk4[0], rwk4[1])
ax[0].plot(rwk5[0], rwk5[1])
ax[1].plot(rwks1)
ax[1].plot(rwks2)
ax[1].plot(rwks3)
ax[1].plot(rwks4)
ax[1].plot(rwks5)
ax[0].set_title("grafico random wlaks", fontsize = 12)
ax[1].set_title("grafico spostamento", fontsize = 12)
ax[0].set_xlabel(r'$\Delta x$')
ax[0].set_ylabel(r'$\Delta y$')
ax[1].set_xlabel("numero passi")
ax[1].set_ylabel(r'$\Delta s$')
plt.show()




