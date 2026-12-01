"""
Curva de calibración: absorbancia vs. concentración relativa (factor de dilución) con ajuste exponencial y R².

Entrada: absorbancias y volúmenes escritos en el script
Salida:  gráfica de la curva y ecuación del ajuste en consola

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl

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

# ---- ABSORBANCIAS EXPERIMENTALES ----
y = np.array([2.15, 1.73, 1.60, 0.71, 0.32, 0.09, 0.07, 0.07, 0.06, 0.04])

# ---- CONCENTRACIONES RELATIVAS ----
volumenes_stock_uL = np.array([250, 225, 200, 100, 50, 10, 5, 1, 0.5, 0.5])
volumenes_totales_uL = np.array([12500, 12500, 12500, 12500, 12500,
                                 12500, 12500, 12500, 20000, 40000])

x = volumenes_stock_uL / volumenes_totales_uL

# ---------------------------------------------------
from scipy.optimize import curve_fit

def expo(x, a, b, c):
    return a*np.exp(b*x) + c

popt, _ = curve_fit(expo, x, y, p0=[0.05,100,0.05], maxfev=10000)

x_fine = np.linspace(x.min(), x.max(), 500)
y_fine = expo(x_fine, *popt)

# R²
y_pred = expo(x, *popt)
ss_res = np.sum((y-y_pred)**2)
ss_tot = np.sum((y-np.mean(y))**2)
r2 = 1-ss_res/ss_tot

# ---------------------------------------------------
# GRÁFICO
# ---------------------------------------------------
plt.figure(figsize=(8,6))

plt.scatter(x, y,
            color='crimson',
            s=60,
            zorder=5,
            label='Experimental Data')

plt.plot(x_fine,
         y_fine,
         color='black',
         linewidth=2,)

plt.xscale("log")
plt.plot(x_fine,y_fine,'k',lw=2,
         label=f'Exponential fit\n$R^2$={r2:.4f}')

plt.xlabel('Relative Concentration (dilution factor)')
plt.ylabel('UV-Vis Absorbance (a.u.)')
plt.title('Calibration Curve', fontsize=12, fontweight='bold')

plt.legend(framealpha=0.9)
plt.grid(False)

plt.tight_layout()
plt.show()

# ---------------------------------------------------
# ECUACIÓN
# ---------------------------------------------------
a, b, c = popt
print("Exponential Fit:")
print(f"A = {a:.4f} * exp({b:.4f} * x) + {c:.4f}")
print(f"R² = {r2:.5f}")
