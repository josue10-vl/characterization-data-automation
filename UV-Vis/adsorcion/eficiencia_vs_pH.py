"""
Eficiencia de absorción (%) vs. pH con ajuste gaussiano y gaussiano asimétrico.

Entrada: datos escritos en el script
Salida:  gráfica y parámetros del ajuste en consola

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
from scipy.optimize import curve_fit
from scipy.special import erf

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

# ---- DATOS ----
pH = np.array([1, 3, 6, 8, 11], dtype=float)

PET  = np.array([0.09238, 0.16680, 0.27544, 0.23162, 0.24959])
SAND = np.array([0.08259, 0.10034, 0.22088, 0.22864, 0.25040])
FUNC = np.array([0.05118, 0.06287, 0.25287, 0.26951, 0.28712])

pct_sand = np.abs(PET - SAND) / PET * 100
pct_func = np.abs(PET - FUNC) / PET * 100

# ---- MODELOS ----
def gaussiana(x, A, mu, sigma):
    return A * np.exp(-((x - mu)**2) / (2 * sigma**2))

def gauss_asimetrica(x, A, mu, sigma, alpha):
    gauss = A * np.exp(-((x - mu)**2) / (2 * sigma**2))
    skew  = 1 + erf(alpha * (x - mu) / (sigma * np.sqrt(2)))
    return gauss * skew

# ---- AJUSTES ----
pH_smooth = np.linspace(0.5, 12, 300)

# Rojo: gaussiana simple (ya funcionaba bien)
popt_sand, _ = curve_fit(gaussiana, pH, pct_sand,
                          p0=[46, 3.0, 2.5], maxfev=10000)
print(f"SAND [gaussiana]: A={popt_sand[0]:.2f}%, mu={popt_sand[1]:.2f}, sigma={popt_sand[2]:.2f}")

# Azul: gaussiana asimétrica (cola derecha elevada)
popt_func, _ = curve_fit(gauss_asimetrica, pH, pct_func,
                          p0=[65, 3.0, 2.0, -1.5], maxfev=10000,
                          bounds=([-np.inf, 0, 0.1, -10], [np.inf, 6, 10, 0]))
print(f"FUNC [skew-gauss]: A={popt_func[0]:.2f}%, mu={popt_func[1]:.2f}, "
      f"sigma={popt_func[2]:.2f}, alpha={popt_func[3]:.2f}")

# ---- FIGURA ----
plt.figure(figsize=(7, 5))

# Puntos
plt.scatter(pH, pct_sand, color='red',  marker='s', s=60, zorder=3, label='PET with 12h Sand')
plt.scatter(pH, pct_func, color='blue', marker='^', s=60, zorder=3, label='PET Functionalized Sand')

# Curvas
plt.plot(pH_smooth, gaussiana(pH_smooth, *popt_sand),
         color='red',  linestyle='--')
plt.plot(pH_smooth, gauss_asimetrica(pH_smooth, *popt_func),
         color='blue', linestyle=':')

plt.xlabel("pH")
plt.ylabel("Absorption efficiency (%)")
plt.title("PET with Sand Magnetic Nanoparticles — Absorption vs pH")
plt.xticks(pH)
plt.ylim(bottom=0)
plt.grid(False)
plt.legend(frameon=True, edgecolor="black")
plt.tight_layout()
plt.show()
