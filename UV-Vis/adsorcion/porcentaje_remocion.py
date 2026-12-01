"""
Calcula el porcentaje de cambio de absorbancia respecto a un punto inicial: |(A0 - A)/A0|*100.

Entrada: A0 y absorbancias escritas en el script
Salida:  porcentajes en consola

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import math
import numpy as np

Punto_inicial = 2.26

x1_points  = np.array([0, 8, 12, 16, 32, 52])
y1_points  = np.array([0.3825, 0.6061, 0.8945, 0.3552, 0.6611, 0.6283])

x2_points = np.array([0, 4, 8, 12, 16, 32, 52])
y2_points = np.array([0.2658, 0.2553, 0.1276, 0.1025, 0.2773, 0.3559, 0.314])

def encontrar_porcentajes(punto, lista):
    return np.abs((punto - lista) / punto) * 100

porcentajes1 = encontrar_porcentajes(Punto_inicial, y1_points)
porcentajes2 = encontrar_porcentajes(Punto_inicial, y2_points)

print(porcentajes1)
