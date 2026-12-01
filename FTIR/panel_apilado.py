"""
Panel vertical con varios espectros FTIR (4000-400 cm-1), uno por fila.

Entrada: nombres de .csv y posición de cada leyenda por consola
Salida:  FTIR_panel.png (1200 dpi)

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl

mpl.rcParams["font.family"] = "Arial"
mpl.rcParams["axes.linewidth"] = 1.2
mpl.rcParams["font.size"] = 11
mpl.rcParams["xtick.direction"] = "in"
mpl.rcParams["ytick.direction"] = "in"

carpeta = "C:/Yachay/Octavo/Nanobio/Proyect/XRD_FTIR"

entrada = input("Escribe los archivos FTIR a graficar (sin .csv) separados por coma:\n")
archivos = [f.strip() + ".csv" for f in entrada.split(",")]

# Pedir posición de leyenda para cada archivo
posiciones = []
for i, nombre_archivo in enumerate(archivos):
    nombre = os.path.splitext(nombre_archivo)[0]
    pos = input(f"¿Dónde quieres la leyenda para el gráfico {i+1} ({nombre})? (ej: upper right, upper left, upper center, lower right, lower left): ").strip()
    posiciones.append(pos)

colores = ["black", "blue", "green", "red", "purple", "orange", "gold"]

n = len(archivos)

fig, axes = plt.subplots(n, 1, figsize=(10, 2.5*n))

if n == 1:
    axes = [axes]

for i, nombre_archivo in enumerate(archivos):

    ruta = os.path.join(carpeta, nombre_archivo)
    nombre = os.path.splitext(nombre_archivo)[0]

    df = pd.read_csv(ruta, skiprows=1, sep=",")

    x = df.iloc[:, 0]
    y = df.iloc[:, 1]

    ax = axes[i]
    color = colores[i]

    ax.plot(x, y, color=color, linewidth=1)

    ax.legend([nombre],
              loc=posiciones[i],        # <-- usa la posición ingresada
              frameon=True,
              facecolor="white",
              framealpha=0.4,
              handlelength=1.0,
              fontsize=10.0,
              edgecolor="black")

    ax.grid(False)
    ax.set_xlim(4000, 400)

    if i == n // 2:
        ax.set_ylabel("Intensity (%T)", fontsize=11)

    if i == n - 1:
        ax.set_xlabel("Wavenumber (cm$^{-1}$)", fontsize=11)
        ax.tick_params(axis='x', labelbottom=True)
    else:
        ax.tick_params(axis='x', labelbottom=False)

plt.tight_layout()
plt.subplots_adjust(bottom=0.15)
plt.savefig("FTIR_panel.png", dpi=1200, bbox_inches="tight")
plt.show()
