"""
Espectros UV-Vis de PET + curva de calibración A vs log10([PET]) con regresión lineal.

Entrada: nombres de .TXT por consola; puntos de calibración en el script
Salida:  figura a) espectros, b) calibración con ecuación y R²

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np
from scipy.stats import linregress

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

# ---- CARPETA ----
carpeta = "C:/Yachay/Octavo/Nanobio/Proyect/PET"

# ---- CALIBRATION CURVE DATA (PET) ----
x_cal = np.array([10, 100, 500, 1000, 5000, 10000])
y_cal = np.array([0.036, 0.3045, 0.7368, 1.2266, 1.6313, 1.9333])
logx_cal = np.log10(x_cal)
slope, intercept, r, _, _ = linregress(logx_cal, y_cal)
x_fine = np.logspace(np.log10(x_cal.min()), np.log10(x_cal.max()), 500)
y_fine = slope * np.log10(x_fine) + intercept

# ---- INPUT ARCHIVOS ----
nombres_input = input("Ingrese los nombres de los archivos .TXT separados por coma (sin extensión):\n")
nombres_archivos = [n.strip() + ".TXT" for n in nombres_input.split(",")]
archivos_existentes = [f for f in nombres_archivos if os.path.isfile(os.path.join(carpeta, f))]
if not archivos_existentes:
    print("No se encontraron los archivos indicados.")
    exit()

# ---- COLORES ----
colores = ["black", "blue", "green", "red", "purple", "orange", "gold"]

# ---- FIGURA CON DOS SUBPLOTS ----
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# ---- PLOT 1: Espectros UV-Vis ----
for i, nombre_archivo in enumerate(archivos_existentes):
    ruta_completa = os.path.join(carpeta, nombre_archivo)
    nombre_sin_ext = os.path.splitext(nombre_archivo)[0]
    df = pd.read_csv(ruta_completa, skiprows=17)
    ax1.plot(df["nm"], df["Abs"],
             label=nombre_sin_ext,
             color=colores[i % len(colores)],
             linewidth=1.1)

ax1.set_xlabel("Wavelength (nm)")
ax1.set_ylabel("Absorbance (Arb. U)")
ax1.set_xlim(270, 380)
ax1.grid(False)
ax1.legend(loc="upper right", frameon=True, edgecolor="black", fontsize=9)
ax1.text(-0.12, 1.02, 'a)', transform=ax1.transAxes, fontsize=13, fontweight='bold')

# ---- PLOT 2: Calibration Curve PET ----
ax2.scatter(x_cal, y_cal, color='crimson', zorder=5, s=60, label='Experimental Data')
ax2.plot(x_fine, y_fine, color='black', linewidth=2,
         label=f'Fit: A = {slope:.4f}·log₁₀([PET]) + ({intercept:.4f})\n$R^2$ = {r**2:.5f}')
ax2.set_xscale('log')
ax2.set_xlabel('PET Concentration (ppm)')
ax2.set_ylabel('UV-Vis Absorbance (a.u.)')
ax2.set_title('Calibration Curve — PET', fontsize=12, fontweight='bold')
ax2.legend(fontsize=9, framealpha=0.9)
ax2.grid(False)
for spine in ax2.spines.values():
    spine.set_visible(True)
ax2.text(-0.12, 1.02, 'b)', transform=ax2.transAxes, fontsize=13, fontweight='bold')

plt.tight_layout()
plt.show()
