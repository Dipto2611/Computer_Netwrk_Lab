import math
import numpy as np
import matplotlib.pyplot as plt

# Input
G_max = float(input("Enter max load (G): "))
a = float(input("Enter delay (a): "))

# Range of G values
G = np.arange(0, G_max + 0.1, 0.1) #[0.0, 0.1, 0.2, 0.3, ..., G_max]

# Throughput formulas
pure_aloha = [g * math.exp(-2 * g) for g in G]   #S=Ge−2G
slotted_aloha = [g * math.exp(-g) for g in G]    #S=Ge−G
csma_cd = [g / (1 + 2 * a * g) for g in G]       #S=G/(1+2aG)
csma_ca = [g / (1 + a * g) for g in G]           #S=G/(1+aG)

# Plot
plt.plot(G, pure_aloha, label="Pure ALOHA")
plt.plot(G, slotted_aloha, label="Slotted ALOHA")
plt.plot(G, csma_cd, label="CSMA/CD")
plt.plot(G, csma_ca, label="CSMA/CA")

plt.xlabel("Offered Load (G)")
plt.ylabel("Throughput")
plt.title("ALOHA vs CSMA Performance")

plt.legend()
plt.grid()

plt.show()