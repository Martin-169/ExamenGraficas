import matplotlib.pyplot as plt

productos = ['Cafe', 'Croissant', 'Zumo', 'Sandwich', 'Pastel']
ventas = [120, 85, 60, 45, 75]

plt.figure(figsize=(8, 5))
plt.bar(productos, ventas)
plt.title("Ventas semanales por producto")
plt.xlabel("Productos")
plt.ylabel("Ventas")

plt.show()