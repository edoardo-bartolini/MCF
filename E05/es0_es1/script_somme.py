import sys
sys.path.append('/home/edobar/MCF/MCF/E05/es0')
import somme

S1 = somme.somma_N(10)
R1 = somme.somma_root(10)

print("la somma dei primi 10 numeri naturali è: ", S1)
print("la somma delle radici dei primi 10 numeri naturali è: ", R1)

S2 = somme.somma_e_prodotti(10)
R2 = somme.somma_alfa(10, 0.5)

print("risultato somme e prodotti: ", S2)
print("risultato somme alfa: ", R2)
