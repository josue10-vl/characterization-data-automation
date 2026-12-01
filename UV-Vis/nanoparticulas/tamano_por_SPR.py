"""
Estima el radio de nanopartículas de Ag a partir de la posición del pico SPR: R = 1.25e-10*exp(0.0212*lambda) cm.

Entrada: lambda_SPR en nm por consola
Salida:  radio en nm

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import numpy as np

# R = 1.25e-10 * exp(0.0212 * lambda_SPR)
# R sale en cm segun la ecuacion original, se convierte a nm

lambda_SPR = float(input("Ingrese el valor de lambda_SPR (nm): "))

R_cm = 1.25e-10 * np.exp(0.0212 * lambda_SPR)
R_nm = R_cm * 1e7

print(f"R = {R_nm} nm")
