"""
Cuadrícula de subfiguras a), b), c)... con el número de columnas que elijas; centra la última fila incompleta.

Entrada: nombres de .txt y número de columnas por consola
Salida:  panel_RAMAN.png

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import os
import math
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl

mpl.rcParams["font.family"] = "Arial"
mpl.rcParams["axes.linewidth"] = 1.2
mpl.rcParams["font.size"] = 11
mpl.rcParams["xtick.direction"] = "in"
mpl.rcParams["ytick.direction"] = "in"
mpl.rcParams["xtick.major.size"] = 5
mpl.rcParams["ytick.major.size"] = 5

carpeta = "C:/Yachay/Octavo/Nanobio/Proyect/RAMAN"

entrada = input("Escribe los archivos a graficar separados por coma (sin .txt):\n")
archivos_seleccionados = [f.strip() + ".txt" for f in entrada.split(",")]

n = len(archivos_seleccionados)

ncols = int(input(f"¿Cuántas columnas quieres? (recomendado 3 para {n} archivos): "))
nrows = math.ceil(n / ncols)

# Reordenar archivos para centrar los últimos en la fila incompleta
resto = n % ncols
if resto != 0:
    espacios_vacios = ncols - resto
    espacios_izquierda = espacios_vacios // 2
    archivos_completos = archivos_seleccionados[:n - resto]
    archivos_ultima_fila = archivos_seleccionados[n - resto:]
    archivos_seleccionados = archivos_completos + [None] * espacios_izquierda + archivos_ultima_fila
n_total = len(archivos_seleccionados)

colores = ["black", "blue", "green", "red", "purple", "orange", "gold", "brown", "gray"]

# Sin sharey global
fig, axes = plt.subplots(nrows, ncols, figsize=(5 * ncols, 3.5 * nrows), sharey=False)

axes_flat = axes.flatten() if hasattr(axes, 'flatten') else [axes]

indices_reales = [i for i, f in enumerate(archivos_seleccionados) if f is not None]
ultima_fila_real = max(indices_reales) // ncols

# Compartir escala Y manualmente solo desde fila 2 en adelante
for fila in range(1, nrows):
    indices_fila = [i for i in indices_reales if i // ncols == fila]
    if len(indices_fila) > 1:
        ref_ax = axes_flat[indices_fila[0]]
        for idx in indices_fila[1:]:
            axes_flat[idx].sharey(ref_ax)

# Índices con xticks
indices_con_xticks = set()
for idx in indices_reales:
    fila = idx // ncols
    col = idx % ncols
    if fila == ultima_fila_real:
        indices_con_xticks.add(idx)
    elif fila == ultima_fila_real - 1:
        idx_abajo = (fila + 1) * ncols + col
        if idx_abajo >= n_total or archivos_seleccionados[idx_abajo] is None:
            indices_con_xticks.add(idx)

color_idx = 0
label_idx = 0

# Índice real del segundo gráfico (posición 1,2 → índice 1 en indices_reales)
segundo_grafico_real = indices_reales[1] if len(indices_reales) > 1 else -1

for i, nombre_archivo in enumerate(archivos_seleccionados):
    ax = axes_flat[i]

    if nombre_archivo is None:
        ax.set_visible(False)
        continue

    ruta_completa = os.path.join(carpeta, nombre_archivo)

    if not os.path.exists(ruta_completa):
        print(f"No se encontró: {nombre_archivo}")
        ax.set_visible(False)
        color_idx += 1
        label_idx += 1
        continue

    df = pd.read_csv(ruta_completa, sep="\t", header=None, decimal=",")
    x = df.iloc[:, 0].astype(float)
    y = df.iloc[:, 1].astype(float)

    color = colores[color_idx % len(colores)]
    color_idx += 1

    ax.plot(x, y, color=color, linewidth=0.8, antialiased=True)
    ax.set_xlim(0, 1500)

    # Leyenda: upper left solo para el segundo gráfico real, resto upper right
    loc_legend = "upper left" if i == segundo_grafico_real else "upper right"
    ax.legend([os.path.splitext(nombre_archivo)[0]],
              loc=loc_legend,
              frameon=True,
              facecolor="white",
              edgecolor="black",
              fontsize=9)

    # Etiqueta a), b), c)...
    letra = chr(ord('a') + label_idx)
    ax.annotate(f"{letra})", xy=(0, 1), xycoords="axes fraction",
                xytext=(-0.15, 1.02), textcoords="axes fraction",
                fontsize=11, fontweight="bold", ha="right", va="bottom")
    label_idx += 1

    ax.grid(False)
    ax.spines["top"].set_visible(True)
    ax.spines["right"].set_visible(True)
    ax.spines["bottom"].set_visible(True)

    if i in indices_con_xticks:
        ax.tick_params(axis='x', labelbottom=True)
    else:
        ax.tick_params(axis='x', labelbottom=False)

    # Ticks Y
    fila = i // ncols
    es_unico_en_fila = (fila == ultima_fila_real and
                        len([x for x in indices_reales if x // ncols == ultima_fila_real]) == 1)
    es_fila_uno = (fila == 0)

    if i % ncols == 0 or es_unico_en_fila or es_fila_uno:
        ax.tick_params(axis='y', labelleft=True)
    else:
        ax.tick_params(axis='y', labelleft=False)

    ax.set_ylabel("")

for j in range(n_total, len(axes_flat)):
    axes_flat[j].set_visible(False)

plt.tight_layout()
plt.subplots_adjust(bottom=0.08, left=0.07)

# Centrar visualmente el último gráfico si está solo en su fila
indices_ultima_fila = [i for i in indices_reales if i // ncols == ultima_fila_real]
if len(indices_ultima_fila) == 1:
    ax_solo = axes_flat[indices_ultima_fila[0]]
    pos = ax_solo.get_position()
    # Mover al centro horizontal de la figura
    nueva_x = 0.5 - pos.width / 2
    ax_solo.set_position([nueva_x, pos.y0, pos.width, pos.height])

fig.text(0.5, 0.01, "Raman Shift (cm$^{-1}$)", ha="center", va="bottom", fontsize=11)
fig.text(0.01, 0.5, "Intensity (a.u.)", ha="left", va="center", rotation="vertical", fontsize=11)

plt.savefig("panel_RAMAN.png", dpi=1200, bbox_inches="tight")
plt.show()
