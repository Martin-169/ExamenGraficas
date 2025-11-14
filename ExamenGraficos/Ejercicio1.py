import matplotlib.pyplot as plt

categorias = ['Comer', 'Transporte', 'Ocio', 'Otros']
gasto = [250, 60, 90, 40]

plt.figure(figsize=(8, 5))
plt.pie(gasto, labels=categorias, autopct='%1.1f%%', startangle=90, colors=["#D12525", "#36AAE0", "#B3FF03", "#E616CA"])

plt.title('Distribucion de los gastos mensuales')

plt.tight_layout()
plt.legend()

plt.show()