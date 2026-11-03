import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

class particella():
    """
    Classe per raprresentare una generica particella di massa m, carica q, velocità iniziale v_0, nello spazio R3, di coordinate (x, y, z)

    Parametri:
    ----------------------------------------------------------------------------------
    x: coordinata x 
    y: coordinata y
    z: coordinata z
    m: massa della particella (espressa in MeV/c^2)
    q: carica della particella (rispetto alla carica fondamentale dell'elettrone)
    v_0: velocità iniziale della particella
    """
    def __init__(self, x, y, z, m, q, v_0):
        self.x = x
        self.y = y
        self.z = z
        self.m = m
        self.q = q
        self.v_0 = v_0

    def posizione(self):
        return "La particella si trova nella posizione: ({:}, {:}, {:})".format(self.x, self.y, self.z)

    def massa_carica(self):
        return "La particella ha massa: {:} MeV/c^2 e carica {:} e-".format(self.m, self.q)

    def traslazione(self, dx, dy, dz):
        self.x = self.x + dx
        self.y = self.y + dy
        self.z = self.z + dz
        return "Ora la particella si trova nella posizione: ({:}, {:}, {:})".format(self.x, self.y, self.z)

    def __lt__(self, other):
        return self.m < other.m

    def __gt__(self, other):
        return self.m > other.m











