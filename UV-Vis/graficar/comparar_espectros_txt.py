"""
Superpone varios espectros UV-Vis .txt en una misma gráfica para compararlos.

Entrada: nombres de archivos .txt (sin extensión) separados por coma
Salida:  ventana de matplotlib con todas las curvas y la leyenda fuera del gráfico

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl

# ---- ESTILO IGUAL A TU IMAGEN ----
mpl.rcParams["figure.figsize"] = (8, 6)
mpl.rcParams["font.family"] = "serif"
mpl.rcParams["axes.linewidth"] = 1.5
mpl.rcParams["font.size"] = 12
mpl.rcParams["xtick.direction"] = "in"
mpl.rcParams["ytick.direction"] = "in"
mpl.rcParams["xtick.major.width"] = 1.3
mpl.rcParams["ytick.major.width"] = 1.3
mpl.rcParams["xtick.major.size"] = 6
mpl.rcParams["ytick.major.size"] = 6

# ---- TU CARPETA ----
carpeta = "C:/Yachay/Decimo/nanoes"

# Ingresar nombres de archivos separados por coma
nombres_input = input("Ingrese los nombres de los archivos .txt separados por coma (sin la extensión):\n")
nombres_archivos = [nombre.strip() + ".txt" for nombre in nombres_input.split(",")]

# Comprobar que los archivos existen
archivos_existentes = [f for f in nombres_archivos if os.path.isfile(os.path.join(carpeta, f))]
if not archivos_existentes:
    print("No se encontraron los archivos indicados.")
    exit()

# ---- COLORES ----
colores = [
    "pink",
    "black",
    "blue",
    "green",
    "red",
    "purple",
    "orange",
    "gold",
    "lime",
    "cyan",
    "purple",
    "grey",
    "springgreen"
]

# ---- GRÁFICO ----
plt.figure()

for i, nombre_archivo in enumerate(archivos_existentes):
    ruta_completa = os.path.join(carpeta, nombre_archivo)
    nombre_sin_extension = os.path.splitext(nombre_archivo)[0]

    df = pd.read_csv(ruta_completa, skiprows=17)

    x = df["nm"]
    y = df["Abs"]

    plt.plot(
        x, y,
        label=nombre_sin_extension,
        color=colores[i % len(colores)],
        linewidth=1.1
    )

plt.xlabel("Wavelength (nm)")
plt.ylabel("Absorbance (Arb. U)")

plt.xlim(200, 400)

plt.grid(True, linewidth=0.4, linestyle="--", alpha=0.5)

# ---- LEYENDA FUERA DEL CUADRANTE ----
plt.legend(
    loc="center left",
    bbox_to_anchor=(1.02, 0.5),
    frameon=True,
    edgecolor="black",
    fontsize=10
)

# Ajuste para que no se corte la leyenda
plt.tight_layout(rect=[0, 0, 0.85, 1])

plt.show()
