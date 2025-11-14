import matplotlib.pyplot as plt
import pandas as pd

dades = {
"Edad": [16, 17, 16, 18, 17, 19, 18, 17],
"Nota": [6.5, 7.0, 5.5, 8.0, 6.0, 9.0, 7.5, 8.5]
}
df = pd.DataFrame(dades)

plt.figure(figsize=(8, 5))
plt.scatter(df["Nota"], df["Edad"], marker="o", color='purple')

plt.title("Relación entre edad y nota final")
plt.xlabel("Notas")
plt.ylabel("Edades")

plt.tight_layout()

plt.show()