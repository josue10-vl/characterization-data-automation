"""
Figura de 2 paneles: espectros UV-Vis (.csv) a la izquierda y curva de calibración exponencial a la derecha.

Entrada: nombres de .csv por consola; datos de calibración en el script
Salida:  figura de 2 paneles y ecuación del ajuste en consola

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl
from scipy.optimize import curve_fit

# ---- ESTILO GENERAL ----
mpl.rcParams["font.family"] = "serif"
mpl.rcParams["axes.linewidth"] = 1.5
mpl.rcParams["font.size"] = 12
mpl.rcParams["xtick.direction"] = "in"
mpl.rcParams["ytick.direction"] = "in"
mpl.rcParams["xtick.major.width"] = 1.3
mpl.rcParams["ytick.major.width"] = 1.3
mpl.rcParams["xtick.major.size"] = 6
mpl.rcParams["ytick.major.size"] = 6

# =====================================================
# FIGURA CON 2 SUBPLOTS (izquierda: UV-Vis, derecha: calibración)
# =====================================================
fig, (ax_izq, ax_der) = plt.subplots(1, 2, figsize=(15, 6))

# =====================================================
# SUBPLOT IZQUIERDO: ESPECTROS UV-Vis
# =====================================================
carpeta = "C:/Yachay/TESIS/UV"

nombres_input = input("Ingrese los nombres de los archivos .csv separados por coma (sin la extensión):\n")
nombres_archivos = [nombre.strip() + ".csv" for nombre in nombres_input.split(",")]

archivos_existentes = [f for f in nombres_archivos if os.path.isfile(os.path.join(carpeta, f))]
if not archivos_existentes:
    print("No se encontraron los archivos indicados.")
    exit()

colores = [
    "pink", "black", "blue", "green", "red", "purple", "orange",
    "gold", "lime", "cyan", "purple", "grey", "springgreen"
]

for i, nombre_archivo in enumerate(archivos_existentes):
    ruta_completa = os.path.join(carpeta, nombre_archivo)
    nombre_sin_extension = os.path.splitext(nombre_archivo)[0]

    df = pd.read_csv(ruta_completa)

    col_x = [c for c in df.columns if "Wavelength" in c][0]
    col_y = [c for c in df.columns if "Absorbance" in c][0]

    x_uv = df[col_x]
    y_uv = df[col_y]

    ax_izq.plot(
        x_uv, y_uv,
        label=nombre_sin_extension,
        color=colores[i % len(colores)],
        linewidth=1.1
    )

ax_izq.set_xlabel("Wavelength (nm)")
ax_izq.set_ylabel("Absorbance (Arb. U)")
ax_izq.set_xlim(200, 900)
ax_izq.grid(True, linewidth=0.4, linestyle="--", alpha=0.5)

ax_izq.legend(
    loc="upper left",
    bbox_to_anchor=(1.02, 1),
    frameon=True,
    edgecolor="black",
    fontsize=10
)

# =====================================================
# SUBPLOT DERECHO: CURVA DE CALIBRACIÓN
# =====================================================
y = np.array([2.15, 1.73, 1.60, 0.71, 0.32, 0.09, 0.07, 0.07, 0.06, 0.04])

volumenes_stock_uL = np.array([250, 225, 200, 100, 50, 10, 5, 1, 0.5, 0.5])
volumenes_totales_uL = np.array([12500, 12500, 12500, 12500, 12500,
                                  12500, 12500, 12500, 20000, 40000])

x = volumenes_stock_uL / volumenes_totales_uL

def expo(x, a, b, c):
    return a * np.exp(b * x) + c

popt, _ = curve_fit(expo, x, y, p0=[0.05, 100, 0.05], maxfev=10000)

x_fine = np.linspace(x.min(), x.max(), 500)
y_fine = expo(x_fine, *popt)

y_pred = expo(x, *popt)
ss_res = np.sum((y - y_pred) ** 2)
ss_tot = np.sum((y - np.mean(y)) ** 2)
r2 = 1 - ss_res / ss_tot

ax_der.scatter(x, y, color='crimson', s=60, zorder=5, label='Experimental Data')
ax_der.plot(x_fine, y_fine, color='black', linewidth=2,
            label=f'Exponential fit\n$R^2$={r2:.4f}')

ax_der.set_xscale("log")
ax_der.set_xlabel('Relative Concentration (dilution factor)')
ax_der.set_ylabel('UV-Vis Absorbance (a.u.)')
ax_der.set_title('Calibration Curve', fontsize=12, fontweight='bold')
ax_der.legend(framealpha=0.9)
ax_der.grid(False)

# =====================================================
# AJUSTE FINAL Y GUARDADO
# =====================================================
plt.tight_layout()
plt.show()

# ---------------------------------------------------
# ECUACIÓN DEL AJUSTE (exponencial)
# ---------------------------------------------------
a, b, c = popt
print("Exponential Fit:")
print(f"A = {a:.4f} * exp({b:.4f} * x) + {c:.4f}")
print(f"R² = {r2:.5f}")
