#Analizador de Produção de energia
from datetime import datetime
from cores import Cores
import matplotlib.pylab as plt
import numpy as np
c = Cores

energia = np.arange(20, 220, 7)

dias = []
for ult_dias in range(1, 30, +1):
    dias.append(ult_dias)

x = dias
y = energia

minim = c.verde_claro + f"Esse é o minimo de energia produzida durante os 30 dias {np.min(energia)}KWh" + c.resetar
med = c.amarelo_claro + f"Essa é a média de energia produzida durante os 30 dias {np.mean(energia)}KWh" + c.resetar
maxi = c.verde_claro + f"Esse é o máximo de energia produzida durante os 30 dias {np.max(energia)}KWh" + c.resetar

with open("relatorio.txt", "w") as f:
    f.writelines([f" {minim}\n {med}\n {maxi}"])

plt.plot(x, y, color="blue")
plt.xlabel("Dias de produção", color="red")
plt.ylabel("Energia em KWh", color="orange")
plt.title("Analizador de Produção de Energia", color="purple")
plt.show()

