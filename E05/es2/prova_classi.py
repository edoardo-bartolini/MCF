import sys
sys.path.append("/home/edobar/MCF/MCF/E05/es2")
import classi

myp1 = classi.particella(0, 0, 0, 0.5, 1, 2)
pos1 = myp1.posizione()
m_q1 = myp1.massa_carica()
print(pos1)
print(m_q1)
"""
new_pos1 = myp1.traslazione(1, 2, 3)
print(new_pos1)
"""
myp2 = classi.particella(1, 0, 0, 1, 3, 0)
pos2 = myp2.posizione()
m_q2 = myp2.massa_carica()
print(pos2)
print(m_q2)

bool1 = myp1 > myp2
bool2 = myp1 < myp2
print(bool1)
print(bool2)
