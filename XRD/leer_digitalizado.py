"""
Lee un difractograma digitalizado desde una imagen (x_pixel, y_pixel, intensidad) y lo grafica.

Entrada: un .txt con tres columnas
Salida:  ventana de matplotlib

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("C:/Yachay/Octavo/Nanobio/Proyect/XDRPLOTS/Original Sample.txt", skiprows=1)

x_pixel = data[:,0]
y_pixel = data[:,1]
intensity = data[:,2]

plt.figure()

plt.plot(x_pixel, intensity, marker=".", linestyle="-")

plt.xlabel("x_pixel")
plt.ylabel("Normalized Intensity")
plt.title("Digitized XRD Spectrum")

plt.show()
