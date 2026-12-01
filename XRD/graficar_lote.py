"""
Grafica en lote todos los difractogramas (.txt) de una carpeta: intensidad vs. 2-theta.

Entrada: carpeta con .txt (separados por tabulación)
Salida:  un PNG (600 dpi) por difractograma

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl

# --- Estética tipo Origin ---
mpl.rcParams["figure.figsize"] = (12, 4)
mpl.rcParams["font.family"] = "Arial"
mpl.rcParams["axes.linewidth"] = 1.2
mpl.rcParams["font.size"] = 11
mpl.rcParams["xtick.direction"] = "in"
mpl.rcParams["ytick.direction"] = "in"
mpl.rcParams["xtick.major.size"] = 5
mpl.rcParams["ytick.major.size"] = 5

carpeta = "C:/Yachay/Octavo/Nanobio/Proyect/XRD_FTIR"
archivos_txt = [f for f in os.listdir(carpeta) if f.endswith(".txt")]

carpeta_salida = "C:/Yachay/Octavo/Nanobio/Proyect/XDRPLOTS"
os.makedirs(carpeta_salida, exist_ok=True)

for nombre_archivo in archivos_txt:
    ruta_completa = os.path.join(carpeta, nombre_archivo)
    nombre_sin_extension = os.path.splitext(nombre_archivo)[0]

    df = pd.read_csv(ruta_completa, skiprows=1, sep="\t")

    x = df.iloc[:, 0]
    y = df.iloc[:, 1]

    fig, ax = plt.subplots()

    ax.plot(x, y, color="black", linewidth=0.8, antialiased=True)

    ax.set_xlabel(r"2$\theta$ (°)")
    ax.set_ylabel("Intensity (cps)")
    
    ax.legend([nombre_sin_extension],
              loc="upper right",
              frameon=True,
              facecolor="white",
              edgecolor="black")

    # Sin grid (Origin casi nunca usa grid)
    ax.grid(False)

    # Solo marco exterior
    ax.spines["top"].set_visible(True)
    ax.spines["right"].set_visible(True)

    # Ajustar márgenes
    plt.tight_layout()

    ruta_salida = os.path.join(carpeta_salida, nombre_sin_extension + ".png")
    plt.savefig(ruta_salida, dpi=600, bbox_inches="tight")
    plt.close()
