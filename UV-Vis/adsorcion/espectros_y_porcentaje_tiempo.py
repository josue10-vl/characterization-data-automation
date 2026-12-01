"""
Figura de 3 paneles: dos grupos de espectros y el porcentaje de absorbancia vs. tiempo (con y sin PEG).

Entrada: dos listas de .TXT por consola; puntos de % escritos en el script
Salida:  figura a), b), c)

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np

# ---- ESTILO ----
mpl.rcParams["font.family"] = "serif"
mpl.rcParams["axes.linewidth"] = 1.5
mpl.rcParams["font.size"] = 12
mpl.rcParams["xtick.direction"] = "in"
mpl.rcParams["ytick.direction"] = "in"
mpl.rcParams["xtick.major.width"] = 1.3
mpl.rcParams["ytick.major.width"] = 1.3
mpl.rcParams["xtick.major.size"] = 6
mpl.rcParams["ytick.major.size"] = 6

# ---- CARPETAS ----
carpeta_1 = "C:/Yachay/Octavo/Nanobio/Proyect/CICLOS"
carpeta_2 = "C:/Yachay/Octavo/Nanobio/Proyect/CICLOS"

# ---- DATOS PLOT DERECHO ----
Punto_inicial = 2.26
x1_points  = np.array([1,2,3,4,5,6,7,8,9,10])
y1_points  = np.array([0.6584, 0.6241, 0.6059, 0.6051, 0.5514, 0.54, 0.523, 0.5166, 0.3566, 0.2941])
x2_points = np.array([1,2,3,4,5,6,7,8,9,10])
y2_points = np.array([0.2371, 0.1918, 0.1811, 0.1689, 0.1504, 0.1429, 0.1303, 0.1293, 0.1148, 0.1045])

# Calcular porcentajes
def encontrar_porcentajes(punto, lista):
    return np.abs((punto - lista) / punto) * 100

percentajes1 = encontrar_porcentajes(Punto_inicial, y1_points)
percentajes2 = encontrar_porcentajes(Punto_inicial, y2_points)

print(percentajes1)
print(percentajes2)


maximo = np.max(np.concatenate((percentajes1, percentajes2)))

# ---- INPUT ARCHIVOS ----
print("=== Carpeta 1 ===")
input_1 = input("Archivos (sin extensión, separados por coma):\n")
archivos_1 = [n.strip() + ".TXT" for n in input_1.split(",")]
archivos_1 = [f for f in archivos_1 if os.path.isfile(os.path.join(carpeta_1, f))]

print("\n=== Carpeta 2 ===")
input_2 = input("Archivos (sin extensión, separados por coma):\n")
archivos_2 = [n.strip() + ".TXT" for n in input_2.split(",")]
archivos_2 = [f for f in archivos_2 if os.path.isfile(os.path.join(carpeta_2, f))]

# ---- COLORES ----
colores = colores = [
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

colores_sin_azul = [c for c in colores if c != "blue"]

# ---- FIGURA 1 fila x 3 columnas ----
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(18, 5))

# ---- a) Espectros carpeta 1 ----
for i, archivo in enumerate(archivos_1):
    df = pd.read_csv(os.path.join(carpeta_1, archivo), skiprows=17)
    ax1.plot(df["nm"], df["Abs"],
             label=os.path.splitext(archivo)[0],
             color=colores_sin_azul[i % len(colores_sin_azul)] if len(archivos_1) < 8 else colores[i % len(colores)],
             linewidth=1.1)
ax1.set_xlabel("Wavelength (nm)")
ax1.set_ylabel("Absorbance (Arb. U)")
ax1.set_xlim(270, 380)
ax1.grid(False)
ax1.legend(loc="upper right", frameon=True, edgecolor="black", fontsize=9)
ax1.text(-0.12, 1.02, 'a)', transform=ax1.transAxes, fontsize=15, fontweight='bold')

# ---- b) Espectros carpeta 2 ----
for i, archivo in enumerate(archivos_2):
    df = pd.read_csv(os.path.join(carpeta_2, archivo), skiprows=17)
    ax2.plot(df["nm"], df["Abs"],
             label=os.path.splitext(archivo)[0],
             color=colores[i % len(colores)], linewidth=1.1)
ax2.set_xlabel("Wavelength (nm)")
ax2.set_ylabel("Absorbance (Arb. U)")
ax2.set_xlim(270, 380)
ax2.grid(False)
ax2.legend(loc="upper right", frameon=True, edgecolor="black", fontsize=9)
ax2.text(-0.12, 1.02, 'b)', transform=ax2.transAxes, fontsize=15, fontweight='bold')

# ---- c) Absorbancia vs Tiempo — BARRAS SOLAPADAS ----
all_times = np.array([0, 4, 8, 12, 16, 32, 52])

def fill_series(x_ref, x_data, y_data):
    y_full = np.full(len(x_ref), np.nan)
    for i, t in enumerate(x_ref):
        idx = np.where(x_data == t)[0]
        if len(idx) > 0:
            y_full[i] = y_data[idx[0]]
    return y_full

y1_full = fill_series(all_times, x1_points, percentajes1)
y2_full = fill_series(all_times, x2_points, percentajes2)

x_pos = np.arange(len(all_times))
bar_width = 0.6

# Serie 2 (With PEG) primero — queda detrás
mask2 = ~np.isnan(y2_full)
ax3.bar(x_pos[mask2], y2_full[mask2],
        width=bar_width, color='orange', alpha=0.5,
        label='With PEG', zorder=2)

# Serie 1 (Without PEG) encima — queda al frente
mask1 = ~np.isnan(y1_full)
ax3.bar(x_pos[mask1], y1_full[mask1],
        width=bar_width, color='navy', alpha=0.65,
        label='Without PEG', zorder=3)

ax3.axhline(y=maximo, color='black', linestyle='--', linewidth=1.0, zorder=1)

yticks_base = [0, 20, 40, 60, 80, 100]
yticks_nuevos = sorted(set(yticks_base + [round(maximo, 1)]))
ax3.set_yticks(yticks_nuevos)
ax3.set_yticklabels([f"{v:.1f}" if v == round(maximo, 1) else f"{int(v)}" for v in yticks_nuevos])

ax3.set_xlabel("Time (h)")
ax3.set_ylabel("Percentage of Absorbance (%)")
ax3.set_ylim(0, 100)
ax3.grid(False)
ax3.set_xticks(x_pos)
ax3.set_xticklabels([str(v) for v in all_times])
ax3.legend(loc="upper right", frameon=True, edgecolor="black", fontsize=8)
ax3.text(-0.25, 1.02, 'c)', transform=ax3.transAxes, fontsize=15, fontweight='bold')

plt.tight_layout()
plt.subplots_adjust(wspace=0.35)
plt.show()
