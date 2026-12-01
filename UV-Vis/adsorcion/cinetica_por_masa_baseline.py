"""
Igual que cinetica_por_masa.py pero restando la línea base (máximo - mínimo) antes del ajuste.

Entrada: máximos y mínimos escritos en el script (salen de extraer/)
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

# ---- DATOS ----
tiempos = np.array([0, 4, 8, 12, 16, 32, 52])

# máximos
ymax_005 = np.array([0.2613, 0.2789, 0.2844, 0.2810, 0.3762, 0.2886, 0.3014])
ymax_01  = np.array([0.2654, 0.2866, 0.2783, 0.2852, 0.3056, 0.3390, 0.3505])
ymax_02  = np.array([0.2952, 0.3310, 0.3206, 0.3682, 0.3923, 0.4130, 0.4712])

# mínimos (baseline)
ymin_005 = np.array([-0.0060, 0.0128, 0.0242, 0.0197, 0.1252, 0.0210, 0.0414])
ymin_01  = np.array([-0.0179, 0.0087, 0.0141, 0.0246, 0.0412, 0.0781, 0.0854])
ymin_02  = np.array([0.0100, 0.0646, 0.0526, 0.0894, 0.1236, 0.1535, 0.2021])

# ---- CORRECCIÓN DE BASELINE ----
y_005 = ymax_005 - ymin_005
y_01  = ymax_01  - ymin_01
y_02  = ymax_02  - ymin_02

# ---- FUNCION R2 ----
def calcular_r2(x, y, coef):
    y_pred = np.polyval(coef, x)
    ss_res = np.sum((y - y_pred)**2)
    ss_tot = np.sum((y - np.mean(y))**2)
    return 1 - ss_res/ss_tot

# ---- AJUSTES ----
fit_005 = np.polyfit(tiempos, y_005, 1)
fit_01  = np.polyfit(tiempos, y_01, 1)
fit_02  = np.polyfit(tiempos, y_02, 1)

# ---- R2 ----
r2_005 = calcular_r2(tiempos, y_005, fit_005)
r2_01  = calcular_r2(tiempos, y_01, fit_01)
r2_02  = calcular_r2(tiempos, y_02, fit_02)

# ---- PRINT RESULTADOS ----
print(f"0.05 g -> m = {fit_005[0]:.5f}, R² = {r2_005:.4f}")
print(f"0.1  g -> m = {fit_01[0]:.5f}, R² = {r2_01:.4f}")
print(f"0.2  g -> m = {fit_02[0]:.5f}, R² = {r2_02:.4f}")

# criterio simple de linealidad
def es_lineal(r2):
    return "Lineal" if r2 > 0.95 else "No claramente lineal"

print("\nEvaluación:")
print(f"0.05 g: {es_lineal(r2_005)}")
print(f"0.1  g: {es_lineal(r2_01)}")
print(f"0.2  g: {es_lineal(r2_02)}")

# ---- GRAFICA ----
x_fit = np.linspace(0, 52, 200)

c1, c2, c3 = "#1f77b4", "#d62728", "#2ca02c"

plt.figure(figsize=(7.5,5.5))

plt.scatter(tiempos, y_005, color=c1, s=60, edgecolor='black',
            label=f'0.05 g (m = {fit_005[0]:.4f})', zorder=3)

plt.scatter(tiempos, y_01,  color=c2, s=60, edgecolor='black',
            label=f'0.1 g (m = {fit_01[0]:.4f})', zorder=3)

plt.scatter(tiempos, y_02,  color=c3, s=60, edgecolor='black',
            label=f'0.2 g (m = {fit_02[0]:.4f})', zorder=3)

y_fit_005 = np.polyval(fit_005, x_fit)
y_fit_01  = np.polyval(fit_01, x_fit)
y_fit_02  = np.polyval(fit_02, x_fit)

plt.plot(x_fit, y_fit_005, '--', color=c1, linewidth=2)
plt.plot(x_fit, y_fit_01,  '--', color=c2, linewidth=2)
plt.plot(x_fit, y_fit_02,  '--', color=c3, linewidth=2)


# ---- LABELS ----
plt.xlabel("Time (h)")
plt.ylabel("Absorbance (Arb. U)")
plt.xlim(0, 52)

plt.grid(alpha=0.15)
plt.legend(frameon=True, edgecolor="black")

plt.tight_layout()
plt.show()
