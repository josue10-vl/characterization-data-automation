"""
Grafica en lote todos los espectros FTIR (.csv) de una carpeta, con eje invertido (% transmitancia).

Entrada: carpeta con .csv; posición de la leyenda de cada gráfico por consola
Salida:  un PNG (600 dpi) por espectro

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl

mpl.rcParams["figure.figsize"] = (10, 4)
mpl.rcParams["font.family"] = "Arial"
mpl.rcParams["axes.linewidth"] = 1.2
mpl.rcParams["font.size"] = 11
mpl.rcParams["xtick.direction"] = "in"
mpl.rcParams["ytick.direction"] = "in"

carpeta = "C:/Yachay/Noveno/Organica/FTIR"
carpeta_salida = "C:/Yachay/Noveno/Organica/FTIR_PLOTS"
os.makedirs(carpeta_salida, exist_ok=True)

archivos_csv = [f for f in os.listdir(carpeta) if f.endswith(".csv")]

posiciones_validas = [
    "upper right", "upper left", "lower right", "lower left",
    "upper center", "lower center", "center left", "center right", "center"
]

print("\nOpciones de posición:")
for p in posiciones_validas:
    print(f"  - {p}")
print()

posiciones = {}
for i, nombre_archivo in enumerate(archivos_csv):
    nombre = os.path.splitext(nombre_archivo)[0]
    while True:
        pos = input(f"¿Dónde quieres el label para '{nombre}'? ").strip().lower()
        if pos in posiciones_validas:
            posiciones[nombre_archivo] = pos
            break
        else:
            print(f"  Posición no válida. Elige una de la lista.")

for nombre_archivo in archivos_csv:

    ruta = os.path.join(carpeta, nombre_archivo)
    nombre = os.path.splitext(nombre_archivo)[0]

    df = pd.read_csv(ruta, skiprows=1, sep=",")

    x = df.iloc[:, 0]
    y = df.iloc[:, 1]

    fig, ax = plt.subplots()

    ax.plot(x, y, color="black", linewidth=1)

    ax.set_xlabel("Wavenumber (cm$^{-1}$)")
    ax.set_ylabel("% Transmittance")

    ax.invert_xaxis()

    ax.legend([nombre],
              loc=posiciones[nombre_archivo],
              frameon=True,
              facecolor="white",
              edgecolor="black")

    plt.tight_layout()

    plt.savefig(os.path.join(carpeta_salida, nombre + ".png"),
                dpi=600,
                bbox_inches="tight")

    plt.close()

print("\n✓ Todos los gráficos guardados en:", carpeta_salida)
