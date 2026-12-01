"""
Capacidad de adsorción Qt = (C0 - Ct)*V/W en el tiempo, comparando con y sin PEG (barras solapadas).

Entrada: C0, Ct, volumen V y masa W escritos en el script
Salida:  gráfico de barras Qt vs tiempo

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

# ---- DATOS ----
C0 = 2.26

x1_points = np.array([0, 4, 8, 12, 16, 32, 52])
Ct1 = np.array([0.3825, 0.3776, 0.6061, 0.8945, 0.3552, 0.6611, 0.6283])

x2_points = np.array([0, 4, 8, 12, 16, 32, 52])
Ct2 = np.array([0.2658, 0.2553, 0.1276, 0.1025, 0.2773, 0.3559, 0.314])

# ---- PARÁMETROS EXPERIMENTO ----
V = 1.5
W = 0.1

# ---- FUNCIÓN Qt ----
def calcular_Qt(C0, Ct):
    return (C0 - Ct) * V / W

Qt1 = calcular_Qt(C0, Ct1)
Qt2 = calcular_Qt(C0, Ct2)

print(Qt1)
print(Qt2)

# ---- FIGURA ----
fig, ax = plt.subplots(figsize=(8,5))

all_times = np.array([0, 4, 8, 12, 16, 32, 52])

def fill_series(x_ref, x_data, y_data):
    y_full = np.full(len(x_ref), np.nan)
    for i, t in enumerate(x_ref):
        idx = np.where(x_data == t)[0]
        if len(idx) > 0:
            y_full[i] = y_data[idx[0]]
    return y_full

y1_full = fill_series(all_times, x1_points, Qt1)
y2_full = fill_series(all_times, x2_points, Qt2)

x_pos = np.arange(len(all_times))
bar_width = 0.6

mask2 = ~np.isnan(y2_full)
ax.bar(x_pos[mask2], y2_full[mask2],
       width=bar_width, color='orange', alpha=0.5,
       label='With PEG', zorder=2)

mask1 = ~np.isnan(y1_full)
ax.bar(x_pos[mask1], y1_full[mask1],
       width=bar_width, color='navy', alpha=0.65,
       label='Without PEG', zorder=3)

ax.set_xlabel("Time (h)")
ax.set_ylabel("Adsorption capacity $Q_t$ (mg/g)")
ax.set_xticks(x_pos)
ax.set_xticklabels([str(v) for v in all_times])

ax.grid(False)
ax.legend(loc="upper right", frameon=True, edgecolor="black", fontsize=9)

plt.tight_layout()
plt.show()
