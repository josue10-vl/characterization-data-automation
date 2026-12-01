"""
Panel de 5 gráficas vs. tiempo de molienda: tamaño de partícula, Ms, Mr, PET (%) y PEG-PET (%).

Entrada: datos escritos en el script
Salida:  PNG de 5 paneles (ruta al final del script)

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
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

# ---- DATOS ----
x = np.array([0, 4, 8, 12, 16, 32, 52])  # tiempo de molienda (h)

# Tamaño promedio (µm) con error
y_size     = np.array([60, 15, 15, 10, 5, 3.5, 3])
y_size_err = np.array([35,  8,  8,  5, 2.5, 2,  1])

# Magnetización de saturación (emu/g)
y_ms = np.array([50.09, 45.91, 46.73, 46.38, 44.71, 44.71, 46.98])

# Magnetización remanente (emu/g)
y_mr = np.array([0.97, 2.79, 3.5, 4.5, 4.3, 4.7, 5.3])

# PET (%)
y_pet = np.array([83.08, 83.29, 73.18, 60.42, 84.28, 70.75, 72.20])

# PEG-PET (%)
y_pegpet = np.array([88.24, 88.70, 94.35, 95.46, 87.73, 84.25, 86.11])

# ---- COLORES ----
color_main   = "navy"
color_second = "orange"

# ---- FIGURA: 2 filas x 3 columnas (última celda vacía o se omite) ----
fig, axes = plt.subplots(2, 3, figsize=(18, 10))
panel_labels = ['a)', 'b)', 'c)', 'd)', 'e)']

# Aplanar para indexar fácil; vamos a usar axes[0,0..2] y axes[1,0..1]
panels = [axes[0,0], axes[0,1], axes[0,2], axes[1,0], axes[1,1]]
axes[1,2].set_visible(False)  # ocultar celda vacía

# ---- a) Tamaño de partícula ----
ax = panels[0]
ax.errorbar(x, y_size, yerr=y_size_err,
            fmt='o-', color=color_main, linewidth=1.5,
            markersize=6, capsize=4, capthick=1.3,
            elinewidth=1.3, zorder=3)
ax.set_xlabel("Milling Time (h)")
ax.set_ylabel("Average Particle Size (µm)")
ax.set_xticks(x)
ax.grid(False)
ax.text(-0.12, 1.04, panel_labels[0], transform=ax.transAxes, fontsize=15, fontweight='bold')

# ---- b) Magnetización de saturación ----
ax = panels[1]
ax.plot(x, y_ms, 'o-', color=color_main, linewidth=1.5, markersize=6, zorder=3)
ax.set_xlabel("Milling Time (h)")
ax.set_ylabel("Magnetic Saturation (emu/g)")
ax.set_xticks(x)
ax.grid(False)
ax.text(-0.12, 1.04, panel_labels[1], transform=ax.transAxes, fontsize=15, fontweight='bold')

# ---- c) Magnetización remanente ----
ax = panels[2]
ax.plot(x, y_mr, 'o-', color=color_main, linewidth=1.5, markersize=6, zorder=3)
ax.set_xlabel("Milling Time (h)")
ax.set_ylabel("Remanent Magnetization (emu/g)")
ax.set_xticks(x)
ax.grid(False)
ax.text(-0.12, 1.04, panel_labels[2], transform=ax.transAxes, fontsize=15, fontweight='bold')

# ---- d) PET (%) ----
ax = panels[3]
ax.plot(x, y_pet, 'o-', color=color_second, linewidth=1.5, markersize=6, zorder=3)
ax.set_xlabel("Milling Time (h)")
ax.set_ylabel("PET (%)")
ax.set_xticks(x)
ax.set_ylim(50, 100)
ax.grid(False)
ax.text(-0.12, 1.04, panel_labels[3], transform=ax.transAxes, fontsize=15, fontweight='bold')

# ---- e) PEG-PET (%) ----
ax = panels[4]
ax.plot(x, y_pegpet, 'o-', color=color_second, linewidth=1.5, markersize=6, zorder=3)
ax.set_xlabel("Milling Time (h)")
ax.set_ylabel("PEG-PET (%)")
ax.set_xticks(x)
ax.set_ylim(50, 100)
ax.grid(False)
ax.text(-0.12, 1.04, panel_labels[4], transform=ax.transAxes, fontsize=15, fontweight='bold')

plt.tight_layout()
plt.subplots_adjust(wspace=0.4, hspace=0.4)
plt.savefig("C:/Yachay/Octavo/Nanobio/Proyect/plot_5panels.png", dpi=300, bbox_inches='tight')
plt.show()
