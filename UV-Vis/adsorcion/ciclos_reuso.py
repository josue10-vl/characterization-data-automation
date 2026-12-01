"""
Reúso del material: espectros de cada ciclo y % de absorbancia por ciclo con ajuste exponencial decreciente.

Entrada: dos listas de .TXT por consola; % por ciclo en el script
Salida:  figura a), b), c) con R² del ajuste

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np
from scipy.optimize import curve_fit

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
x1_points = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
y1_points = np.array([0.6584, 0.6241, 0.6059, 0.6051, 0.5514, 0.54, 0.523, 0.5166, 0.3566, 0.2941])
x2_points = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
y2_points = np.array([0.2371, 0.1918, 0.1811, 0.1689, 0.1504, 0.1429, 0.1303, 0.1293, 0.1148, 0.1045])

# Calcular porcentajes
def encontrar_porcentajes(punto, lista):
    return np.abs((punto - lista) / punto) * 100

percentajes1 = encontrar_porcentajes(Punto_inicial, y1_points)
percentajes2 = encontrar_porcentajes(Punto_inicial, y2_points)

print(percentajes1)
print(percentajes2)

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
colores = [
    "pink", "black", "blue", "green", "red", "purple",
    "orange", "gold", "lime", "cyan", "purple", "grey", "springgreen"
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
ax1.set_xlim(270, 310)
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
ax2.set_xlim(270, 310)
ax2.grid(False)
ax2.legend(loc="upper right", frameon=True, edgecolor="black", fontsize=9)
ax2.text(-0.12, 1.02, 'b)', transform=ax2.transAxes, fontsize=15, fontweight='bold')

# ---- c) Scatter + Fit exponencial ----

# Modelo de ajuste exponencial decreciente: f(x) = a * exp(-b * x) + c
def exp_decay(x, a, b, c):
    return a * np.exp(-b * x) + c

x_fit = np.linspace(x1_points.min(), x1_points.max(), 300)

# Fit para y1 (Without PEG)
try:
    popt1, _ = curve_fit(exp_decay, x1_points, percentajes1, p0=[50, 0.1, 60], maxfev=5000)
    y1_fit = exp_decay(x_fit, *popt1)
    r2_1 = 1 - np.sum((percentajes1 - exp_decay(x1_points, *popt1))**2) / np.sum((percentajes1 - np.mean(percentajes1))**2)
    label1_fit = f'Without PEG fit (R²={r2_1:.4f})'
except RuntimeError:
    y1_fit = None
    label1_fit = 'Without PEG fit (no converge)'

# Fit para y2 (With PEG)
try:
    popt2, _ = curve_fit(exp_decay, x2_points, percentajes2, p0=[10, 0.1, 85], maxfev=5000)
    y2_fit = exp_decay(x_fit, *popt2)
    r2_2 = 1 - np.sum((percentajes2 - exp_decay(x2_points, *popt2))**2) / np.sum((percentajes2 - np.mean(percentajes2))**2)
    label2_fit = f'With PEG fit (R²={r2_2:.4f})'
except RuntimeError:
    y2_fit = None
    label2_fit = 'With PEG fit (no converge)'

# Scatter puntos
ax3.scatter(x1_points, percentajes1, color='navy', zorder=4, s=50, label='Without PEG')
ax3.scatter(x2_points, percentajes2, color='orange', zorder=4, s=50, label='With PEG')

# Curvas de ajuste
if y1_fit is not None:
    ax3.plot(x_fit, y1_fit, color='navy', linewidth=1.8, linestyle='-', label=label1_fit, zorder=3)
if y2_fit is not None:
    ax3.plot(x_fit, y2_fit, color='orange', linewidth=1.8, linestyle='-', label=label2_fit, zorder=3)

ax3.set_xlabel("Cycle")
ax3.set_ylabel("Percentage of Absorbance (%)")
ax3.set_ylim(0, 150)
ax3.set_xlim(0.5, 10.5)
ax3.set_xticks(x1_points)
ax3.grid(False)
ax3.legend(loc="upper right", frameon=True, edgecolor="black", fontsize=8)
ax3.text(-0.25, 1.02, 'c)', transform=ax3.transAxes, fontsize=15, fontweight='bold')

plt.tight_layout()
plt.subplots_adjust(wspace=0.35)
plt.show()
