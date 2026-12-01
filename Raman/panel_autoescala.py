"""
Panel apilado con escala Y automática calculada solo en la zona visible (100-1500 cm-1).

Entrada: nombres de .txt por consola
Salida:  panel_RAMAN.png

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
mpl.rcParams["xtick.major.size"] = 5
mpl.rcParams["ytick.major.size"] = 5

carpeta = "C:/Yachay/Octavo/Nanobio/Proyect/RAMAN"

entrada = input("Escribe los archivos a graficar separados por coma (sin .txt):\n")
archivos_seleccionados = [f.strip() + ".txt" for f in entrada.split(",")]

colores = ["black", "blue", "green", "red", "purple", "orange", "gold"]

n = len(archivos_seleccionados)

fig, axes = plt.subplots(n, 1, figsize=(10, 3*n))

if n == 1:
    axes = [axes]

for i, nombre_archivo in enumerate(archivos_seleccionados):

    ruta_completa = os.path.join(carpeta, nombre_archivo)

    if not os.path.exists(ruta_completa):
        print(f"No se encontró: {nombre_archivo}")
        continue

    df = pd.read_csv(ruta_completa, sep="\t", header=None, decimal=",")

    x = df.iloc[:, 0].astype(float)
    y = df.iloc[:, 1].astype(float)

    mask = (x >= 100) & (x <= 1500)
    y_visible = y[mask]

    margen = (y_visible.max() - y_visible.min()) * 0.2
    y_low = y_visible.min() - margen
    y_high = y_visible.max() + margen

    color = colores[i] if i < len(colores) else "black"

    ax = axes[i]
    ax.plot(x, y, color=color, linewidth=0.8, antialiased=True)

    ax.set_xlim(100, 1500)
    ax.set_ylim(y_low, y_high)

    ax.legend([os.path.splitext(nombre_archivo)[0]],
              loc="upper right",
              frameon=True,
              facecolor="white",
              edgecolor="black")

    ax.grid(False)
    ax.spines["top"].set_visible(True)
    ax.spines["right"].set_visible(True)
    ax.spines["bottom"].set_visible(True)

    if i == n - 1:
        ax.set_xlabel("Raman Shift (cm$^{-1}$)", fontsize=11)
        ax.tick_params(axis='x', labelbottom=True)
    else:
        ax.set_xlabel("")
        ax.tick_params(axis='x', labelbottom=False)

axes[n // 2].set_ylabel("Intensity (a.u.)", fontsize=11)

plt.tight_layout()
plt.savefig("panel_RAMAN.png", dpi=1200, bbox_inches="tight")
plt.show()
