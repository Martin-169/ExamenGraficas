import matplotlib.pyplot as plt

dias = ['LN', 'MT', 'MC', 'JV', 'VN', 'SD', 'DG']
temperaturas = [14, 15, 17, 18, 19, 20, 16]

plt.figure(figsize=(15, 10), dpi=80)

plt.plot(dias, temperaturas, marker="o", color="red")
plt.title("Evolución de la temperatura semanal")
plt.xlabel("Dias de la semana")
plt.ylabel("Temperatura media")

plt.tight_layout()

plt.show()