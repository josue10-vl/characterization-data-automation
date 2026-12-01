"""
Compara varios espectros Raman apilándolos con desplazamiento vertical (offset) en un solo eje.

Entrada: nombres de .txt por consola
Salida:  ventana de matplotlib

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

carpeta = "C:/Yachay/Octavo/Nanobio/Proyect/RAMAN"

nombres_input = input("Ingrese los nombres sin .txt separados por coma:\n")
nombres_archivos = [n.strip() + ".txt" for n in nombres_input.split(",")]

archivos = [f for f in nombres_archivos if os.path.isfile(os.path.join(carpeta, f))]

if not archivos:
    print("No se encontraron archivos.")
    exit()

fig, ax = plt.subplots(figsize=(10,8))

offset = 0
max_y_total = 0

for archivo in archivos:

    ruta = os.path.join(carpeta, archivo)
    nombre_sin_extension = os.path.splitext(archivo)[0]

    df = pd.read_csv(
        ruta,
        sep="\t",
        header=None,
        names=["Shift","Intensity"],
        decimal=","
    ).dropna()

    x = df["Shift"].astype(float).values
    y = df["Intensity"].astype(float).values

    if x[0] > x[-1]:
        x = x[::-1]
        y = y[::-1]

    # 🔹 Filtrar datos desde 81 hasta 2000
    mask = (x >= 81) & (x <= 2000)
    x_filtrado = x[mask]
    y_filtrado = y[mask]

    ax.plot(x_filtrado, y_filtrado + offset, color="black", linewidth=0.9)

    # 🔹 Etiqueta mejorada - posición a la derecha del gráfico
    y_text = offset + np.max(y_filtrado) * 0.5

    ax.text(
        2050,  # Fuera del área del gráfico
        y_text,
        nombre_sin_extension,
        fontsize=10,
        ha="left",
        va="center"
    )

    # 🔹 Más espacio entre gráficos
    offset += np.max(y_filtrado) * 1.3
    max_y_total = offset

# 🔹 Ajustar los límites de los ejes
ax.set_ylim(0, max_y_total * 1.05)
ax.set_xlim(81, 2000)

ax.set_xlabel("Wavenumber (cm$^{-1}$)", fontsize=11)
ax.set_ylabel("Intensity (arb. units)", fontsize=11)
ax.set_yticks([])
ax.grid(False)

for spine in ax.spines.values():
    spine.set_linewidth(1)

plt.tight_layout()
plt.show()
