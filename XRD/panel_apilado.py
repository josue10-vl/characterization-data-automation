"""
Panel vertical con varios difractogramas (5-80 grados 2-theta) compartiendo eje X.

Entrada: nombres de .txt por consola
Salida:  panel_XRD.png (1200 dpi)

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl

# --- Estética tipo Origin ---
mpl.rcParams["figure.figsize"] = (12, 2.5)
mpl.rcParams["font.family"] = "Arial"
mpl.rcParams["axes.linewidth"] = 1.2
mpl.rcParams["font.size"] = 11
mpl.rcParams["xtick.direction"] = "in"
mpl.rcParams["ytick.direction"] = "in"
mpl.rcParams["xtick.major.size"] = 5
mpl.rcParams["ytick.major.size"] = 5

carpeta = "C:/Yachay/Octavo/Nanobio/Proyect/XRD_FTIR"
carpeta_salida = "C:/Yachay/Octavo/Nanobio/Proyect/XDRPLOTS"
os.makedirs(carpeta_salida, exist_ok=True)

# 🎯 Tú decides el orden
entrada = input("Escribe los archivos a graficar separados por coma (sin .txt):\n")
archivos_seleccionados = [f.strip() + ".txt" for f in entrada.split(",")]

# 🎨 Colores fijos
colores = ["black","blue", "green", "red", "purple", "orange", "gold"]

n = len(archivos_seleccionados)

fig, axes = plt.subplots(n, 1, sharex=True, figsize=(12, 2.5*n))

if n == 1:
    axes = [axes]  # Para que funcione igual si solo hay uno

for i, nombre_archivo in enumerate(archivos_seleccionados):

    ruta_completa = os.path.join(carpeta, nombre_archivo)

    if not os.path.exists(ruta_completa):
        print(f"No se encontró: {nombre_archivo}")
        continue

    df = pd.read_csv(ruta_completa, skiprows=1, sep="\t")

    x = df.iloc[:, 0]
    y = df.iloc[:, 1]

    color = colores[i] #if i < len(colores) else "black"

    ax = axes[i]
    ax.plot(x, y, color=color, linewidth=0.8, antialiased=True)

    ax.legend([os.path.splitext(nombre_archivo)[0]],
              loc="upper right",
              frameon=True,
              facecolor="white",
              edgecolor="black")

    ax.grid(False)
    ax.spines["top"].set_visible(True)
    ax.spines["right"].set_visible(True)

# Solo el último eje lleva xlabel
plt.xlim(5, 80)

axes[-1].set_xlabel(r"2$\theta$ (°)")

axes[n // 2].set_ylabel("Intensity (cps)", fontsize=11)

plt.tight_layout()
plt.subplots_adjust(bottom=0.15)  # <-- agrega espacio abajo

plt.savefig(os.path.join(carpeta_salida, "panel_XRD.png"),
            dpi=1200,
            bbox_inches="tight")

plt.show()
