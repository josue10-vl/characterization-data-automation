"""
Absorbancia vs. pH para PET, PET + arena y PET + arena funcionalizada, con ajuste sigmoide (A_max, k, pH50).

Entrada: datos escritos en el script
Salida:  gráfica y parámetros del ajuste en consola

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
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

# ---- DATOS ----
pH = np.array([1, 3, 6, 8, 11], dtype=float)

datasets = {
    'PET':                     np.array([0.09238, 0.16680, 0.27544, 0.23162, 0.24959]),
    'PET with 12h Sand':       np.array([0.08259, 0.10034, 0.22088, 0.22864, 0.25040]),
    'PET Functionalized Sand': np.array([0.05118, 0.06287, 0.25287, 0.26951, 0.28712]),
}

# ---- MODELO SIGMOIDE ----
def sigmoid(x, A_max, k, pH50):
    return A_max / (1 + np.exp(-k * (x - pH50)))

# ---- AJUSTE ----
fits = {}
for name, y in datasets.items():
    p0 = [max(y), 1.0, 5.0]
    popt, _ = curve_fit(sigmoid, pH, y, p0=p0, maxfev=5000)
    fits[name] = popt
    print(f"{name}: A_max={popt[0]:.4f}, k={popt[1]:.4f}, pH50={popt[2]:.4f}")

pH_smooth = np.linspace(0.5, 12, 300)

# ---- ESTILOS DE CADA SERIE ----
colors  = {
    'PET':                     'black',
    'PET with 12h Sand':       'red',
    'PET Functionalized Sand': 'blue',
}
markers = {
    'PET':                     'o',
    'PET with 12h Sand':       's',
    'PET Functionalized Sand': '^',
}
linestyles = {
    'PET':                     '-',
    'PET with 12h Sand':       '--',
    'PET Functionalized Sand': ':',
}

# ---- FIGURA ----
plt.figure(figsize=(7, 5))

for name, y in datasets.items():
    c  = colors[name]
    m  = markers[name]
    ls = linestyles[name]

    plt.scatter(pH, y, color=c, marker=m, zorder=3, label=name)
    plt.plot(pH_smooth, sigmoid(pH_smooth, *fits[name]), color=c, linestyle=ls)

# ---- LABELS ----
plt.xlabel("pH")
plt.ylabel("Absorbance (Arb. U)")
plt.title("PET with Sand Magnetic Nanoparticles changing PH")

plt.grid(False)
plt.legend(frameon=True, edgecolor="black")
plt.tight_layout()
plt.show()
