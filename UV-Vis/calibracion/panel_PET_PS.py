"""
Panel 2x2 que junta espectros y curvas de calibración de PET y PS en una sola figura.

Entrada: nombres de .TXT de PET y de PS por consola
Salida:  figura 2x2 (a-d)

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

# ---- CARPETAS ----
carpeta_pet = "C:/Yachay/Octavo/Nanobio/Proyect/PET"
carpeta_ps  = "C:/Yachay/Octavo/Nanobio/Proyect/PS"

# ---- CALIBRATION DATA ----
x_pet = np.array([10, 100, 500, 1000, 5000, 10000])
y_pet = np.array([0.036, 0.3045, 0.7368, 1.2266, 1.6313, 1.9333])
slope_pet, intercept_pet, r_pet, _, _ = linregress(np.log10(x_pet), y_pet)
x_fine_pet = np.logspace(np.log10(x_pet.min()), np.log10(x_pet.max()), 500)
y_fine_pet = slope_pet * np.log10(x_fine_pet) + intercept_pet

x_ps = np.array([100, 500, 1000, 5000])
y_ps = np.array([0.2498, 0.3361, 0.4857, 0.5557])
slope_ps, intercept_ps, r_ps, _, _ = linregress(np.log10(x_ps), y_ps)
x_fine_ps = np.logspace(np.log10(x_ps.min()), np.log10(x_ps.max()), 500)
y_fine_ps = slope_ps * np.log10(x_fine_ps) + intercept_ps

# ---- INPUT ARCHIVOS ----
print("=== PET ===")
input_pet = input("Archivos PET (sin extensión, separados por coma):\n")
archivos_pet = [n.strip() + ".TXT" for n in input_pet.split(",")]
archivos_pet = [f for f in archivos_pet if os.path.isfile(os.path.join(carpeta_pet, f))]

print("\n=== PS ===")
input_ps = input("Archivos PS (sin extensión, separados por coma):\n")
archivos_ps = [n.strip() + ".TXT" for n in input_ps.split(",")]
archivos_ps = [f for f in archivos_ps if os.path.isfile(os.path.join(carpeta_ps, f))]

# ---- COLORES ----
colores = ["black", "blue", "green", "red", "purple", "orange", "gold"]

# ---- FIGURA 2x2 ----
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
ax_pet_spec, ax_pet_cal = axes[0]
ax_ps_spec,  ax_ps_cal  = axes[1]

# ---- a) PET Espectros ----
for i, archivo in enumerate(archivos_pet):
    df = pd.read_csv(os.path.join(carpeta_pet, archivo), skiprows=17)
    ax_pet_spec.plot(df["nm"], df["Abs"],
                     label=os.path.splitext(archivo)[0],
                     color=colores[i % len(colores)], linewidth=1.1)
ax_pet_spec.set_xlabel("Wavelength (nm)")
ax_pet_spec.set_ylabel("Absorbance (Arb. U)")
ax_pet_spec.set_xlim(270, 380)
ax_pet_spec.grid(False)
ax_pet_spec.legend(loc="upper right", frameon=True, edgecolor="black", fontsize=9)
ax_pet_spec.text(-0.12, 1.02, 'a)', transform=ax_pet_spec.transAxes, fontsize=13, fontweight='bold')

# ---- b) PET Calibration ----
ax_pet_cal.scatter(x_pet, y_pet, color='crimson', zorder=5, s=60, label='Experimental Data')
ax_pet_cal.plot(x_fine_pet, y_fine_pet, color='black', linewidth=2,
                label=f'Fit: A = {slope_pet:.4f}·log₁₀([PET]) + ({intercept_pet:.4f})\n$R^2$ = {r_pet**2:.5f}')
ax_pet_cal.set_xscale('log')
ax_pet_cal.set_xlabel('PET Concentration (ppm)')
ax_pet_cal.set_ylabel('UV-Vis Absorbance (a.u.)')
ax_pet_cal.set_title('Calibration Curve — PET', fontsize=12, fontweight='bold')
ax_pet_cal.legend(fontsize=9, framealpha=0.9)
ax_pet_cal.grid(False)
ax_pet_cal.text(-0.12, 1.02, 'b)', transform=ax_pet_cal.transAxes, fontsize=13, fontweight='bold')

# ---- c) PS Espectros ----
for i, archivo in enumerate(archivos_ps):
    df = pd.read_csv(os.path.join(carpeta_ps, archivo), skiprows=17)
    ax_ps_spec.plot(df["nm"], df["Abs"],
                    label=os.path.splitext(archivo)[0],
                    color=colores[i % len(colores)], linewidth=1.1)
ax_ps_spec.set_xlabel("Wavelength (nm)")
ax_ps_spec.set_ylabel("Absorbance (Arb. U)")
ax_ps_spec.set_xlim(270, 380)
ax_ps_spec.grid(False)
ax_ps_spec.legend(loc="upper right", frameon=True, edgecolor="black", fontsize=9)
ax_ps_spec.text(-0.12, 1.02, 'c)', transform=ax_ps_spec.transAxes, fontsize=13, fontweight='bold')

# ---- d) PS Calibration ----
ax_ps_cal.scatter(x_ps, y_ps, color='crimson', zorder=5, s=60, label='Experimental Data')
ax_ps_cal.plot(x_fine_ps, y_fine_ps, color='black', linewidth=2,
               label=f'Fit: A = {slope_ps:.4f}·log₁₀([PS]) + ({intercept_ps:.4f})\n$R^2$ = {r_ps**2:.5f}')
ax_ps_cal.set_xscale('log')
ax_ps_cal.set_xlabel('PS Concentration (ppm)')
ax_ps_cal.set_ylabel('UV-Vis Absorbance (a.u.)')
ax_ps_cal.set_title('Calibration Curve — PS', fontsize=12, fontweight='bold')
ax_ps_cal.legend(fontsize=9, framealpha=0.9)
ax_ps_cal.grid(False)
ax_ps_cal.text(-0.12, 1.02, 'd)', transform=ax_ps_cal.transAxes, fontsize=13, fontweight='bold')

plt.tight_layout()
plt.subplots_adjust(hspace=0.4)
plt.show()
