import matplotlib.pyplot as plt
import numpy as np

notas = np.random.randint(0, 11, 30)

plt.figure(figsize=(8,5))
plt.hist(notas, bins=11, edgecolor="black", color="yellow")

plt.xlabel("Intervalo de notas")
plt.ylabel("Numero de alumnos")
plt.title("Distribución de notas del examen")

plt.tight_layout()

plt.show()