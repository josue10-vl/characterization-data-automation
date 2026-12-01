"""
Grafica en lote todos los espectros Raman (.txt) de una carpeta, ignorando las líneas de metadatos (#).

Entrada: carpeta con .txt exportados del Raman
Salida:  un PNG por espectro en carpeta_salida

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


carpeta = "C:/Yachay/TESIS/RAMAN/RAMAN2/En crudo/Skin/Blood"
archivos_txt = [f for f in os.listdir(carpeta) if f.lower().endswith(".txt")]

print("Archivos encontrados:", archivos_txt)

carpeta_salida = "C:/Yachay/TESIS/RAMAN/RAMAN2/Plots/SkinBlood"
os.makedirs(carpeta_salida, exist_ok=True)

for nombre_archivo in archivos_txt:
    ruta_completa = os.path.join(carpeta, nombre_archivo)
    nombre_sin_extension = os.path.splitext(nombre_archivo)[0]

    print(f"\nProcesando archivo: {nombre_archivo}")

    try:
        df = pd.read_csv(
            ruta_completa,
            sep="\t",
            comment="#",          # <-- ignora las líneas de metadatos
            header=None,
            names=["Raman Shift", "Intensity"],
            decimal=".",          # <-- los datos usan punto decimal
            encoding="latin1"
        )

        df = df.dropna()
        df = df[df["Raman Shift"].astype(str).str.strip() != ""]

        x = df["Raman Shift"].astype(float)
        y = df["Intensity"].astype(float)

        # Filtrar solo valores positivos de Raman Shift
        mask = x >= 0
        x = x[mask]
        y = y[mask]

        plt.figure(figsize=(7, 5))
        plt.plot(x, y, color="black")

        plt.xlabel("Raman Shift (cm$^{-1}$)")
        plt.ylabel("Intensity (a.u.)")
        plt.title(nombre_sin_extension)

        plt.xlim(10, np.max(x))
        plt.ylim(0, np.max(y[x >= 10]) * 1.05)

        plt.grid(False)

        ruta_salida = os.path.join(carpeta_salida, nombre_sin_extension + ".png")
        plt.savefig(ruta_salida, dpi=300)
        plt.close()

        print(f"OK Guardado en: {ruta_salida}")

    except Exception as e:
        print(f"ERROR al procesar {nombre_archivo}: {e}")
