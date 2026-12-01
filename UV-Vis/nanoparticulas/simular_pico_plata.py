"""
SIMULACIÓN (no son datos medidos): dibuja picos gaussianos en ~420 nm para ilustrar cómo cambia el pico de plata con menos colágeno o más temperatura.

Entrada: ninguna
Salida:  gráfica ilustrativa

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import matplotlib.pyplot as plt
import numpy as np

# Simulación de espectros UV-Vis centrados en el pico de plata (~420 nm)
wavelengths = np.linspace(100, 1000, 900)

# Pico original (basado en la imagen proporcionada)
original = 0.5 * np.exp(-0.5 * ((wavelengths - 420) / 40)**2)

# Pico con menos colágeno (aproximadamente la mitad del original)
less_collagen = 0.25 * np.exp(-0.5 * ((wavelengths - 420) / 40)**2)

# Pico con alta temperatura (ligeramente más alto que el original)
high_temp = 0.6 * np.exp(-0.5 * ((wavelengths - 420) / 40)**2)

# Graficar
plt.figure(figsize=(10, 6))
plt.plot(wavelengths, original, label="Original (50% collagen)", linewidth=2)
plt.plot(wavelengths, less_collagen, label="Reduced collagen (ambient)", linestyle='--')
plt.plot(wavelengths, high_temp, label="Reduced collagen (high temp)", linestyle='-.')
plt.xlabel("Wavelength (nm)")
plt.ylabel("Absorbance (a.u.)")
plt.title("UV-Vis Absorbance – Silver Nanoparticle Peak")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
