"""
Absorbancia vs. tiempo para tres masas de adsorbente (0.05, 0.1, 0.2 g) con ajuste lineal, pendiente y R².

Entrada: datos escritos en el script
Salida:  gráfica y evaluación de linealidad en consola

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl

# ---- ESTILO ----
mpl.rcParams["font.family"] = "serif"
mpl.rcParams["axes.linewidth"] = 1.5
mpl.rcParams["font.size"] = 13
mpl.rcParams["xtick.direction"] = "in"
mpl.rcParams["ytick.direction"] = "in"

# ---- DATOS NUEVOS ----
tiempos = np.array([0, 4, 8, 12, 16, 32, 52])

y_005 = np.array([0.24462, 0.24191, 0.24240, 0.23918, 0.22591, 0.24094, 0.24157])
y_01  = np.array([0.26019, 0.25887, 0.25049, 0.24469, 0.24010, 0.23599, 0.24070])
y_02  = np.array([0.27049, 0.24885, 0.24763, 0.25451, 0.25276, 0.24553, 0.24512])

# ---- FUNCION R2 ----
def calcular_r2(x, y, coef):
    y_pred = np.polyval(coef, x)
    ss_res = np.sum((y - y_pred)**2)
    ss_tot = np.sum((y - np.mean(y))**2)
    return 1 - ss_res/ss_tot

# ---- AJUSTES LINEALES ----
fit_005 = np.polyfit(tiempos, y_005, 1)
fit_01  = np.polyfit(tiempos, y_01,  1)
fit_02  = np.polyfit(tiempos, y_02,  1)

# ---- R2 ----
r2_005 = calcular_r2(tiempos, y_005, fit_005)
r2_01  = calcular_r2(tiempos, y_01,  fit_01)
r2_02  = calcular_r2(tiempos, y_02,  fit_02)

print(f"0.05 g -> m = {fit_005[0]:.6f}, R² = {r2_005:.4f}")
print(f"0.1  g -> m = {fit_01[0]:.6f},  R² = {r2_01:.4f}")
print(f"0.2  g -> m = {fit_02[0]:.6f},  R² = {r2_02:.4f}")

def es_lineal(r2):
    return "Lineal" if r2 > 0.95 else "No claramente lineal"

print("\nEvaluación:")
print(f"0.05 g: {es_lineal(r2_005)}")
print(f"0.1  g: {es_lineal(r2_01)}")
print(f"0.2  g: {es_lineal(r2_02)}")

# ---- GRAFICA ----
x_fit = np.linspace(-1, 55, 300)

c1, c2, c3 = "#1f77b4", "#d62728", "#2ca02c"

plt.figure(figsize=(7.5, 5.5))

plt.scatter(tiempos, y_005, color=c1, s=60, edgecolor='black',
            label=f'0.05 g (m = {fit_005[0]:.5f})', zorder=3)
plt.scatter(tiempos, y_01,  color=c2, s=60, edgecolor='black',
            label=f'0.1 g  (m = {fit_01[0]:.5f})', zorder=3)
plt.scatter(tiempos, y_02,  color=c3, s=60, edgecolor='black',
            label=f'0.2 g  (m = {fit_02[0]:.5f})', zorder=3)

plt.plot(x_fit, np.polyval(fit_005, x_fit), '--', color=c1, linewidth=2)
plt.plot(x_fit, np.polyval(fit_01,  x_fit), '--', color=c2, linewidth=2)
plt.plot(x_fit, np.polyval(fit_02,  x_fit), '--', color=c3, linewidth=2)

# ---- TICKS FORZADOS EN CADA TIEMPO ----
plt.xticks(tiempos)
plt.xlim(-1, 55)

plt.xlabel("Time (h)")
plt.ylabel("Absorbance (Arb. U)")
plt.grid(alpha=0.15)
plt.legend(frameon=True, edgecolor="black")
plt.tight_layout()
plt.show()
