"""
Grafica en lote todos los espectros UV-Vis (.txt) de una carpeta, uno por archivo.
Busca solo el encabezado nm,Abs, lee los metadatos del equipo y recorta al rango de longitud de onda que pidas.

Entrada: carpeta con .txt del espectrofotómetro (encabezado nm,Abs); rango x_min/x_max por consola
Salida:  un PNG (300 dpi) por espectro en carpeta_salida

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
from pathlib import Path
from io import StringIO
import pandas as pd
import matplotlib.pyplot as plt

# Carpetas de entrada y salida
carpeta = Path("C:/Yachay/Decimo/nanoes/CQDTS")
carpeta_salida = Path("C:/Yachay/Decimo/nanoes/Plots/CQDTS")
carpeta_salida.mkdir(parents=True, exist_ok=True)

# Escoger el rango del eje X (en nm)
x_min = float(input("Longitud de onda inicial (nm): "))
x_max = float(input("Longitud de onda final (nm): "))

if x_min >= x_max:
    raise ValueError("El valor inicial debe ser menor que el valor final.")

archivos_txt = sorted(
    archivo for archivo in carpeta.iterdir()
    if archivo.is_file() and archivo.suffix.lower() == ".txt"
)

for archivo in archivos_txt:
    # Leer el TXT y localizar el encabezado nm,Abs
    lineas = archivo.read_text(encoding="utf-8-sig").splitlines()

    fila_datos = next(
        (
            i for i, linea in enumerate(lineas)
            if [col.strip().lower() for col in linea.split(",")]
            == ["nm", "abs"]
        ),
        None
    )

    if fila_datos is None:
        print(f"Omitido: {archivo.name} no contiene el encabezado nm,Abs.")
        continue

    # Leer los metadatos anteriores al encabezado
    metadata = {}
    for linea in lineas[:fila_datos]:
        if "," in linea:
            clave, valor = linea.split(",", 1)
            metadata[clave.strip()] = valor.strip()

    # Leer las columnas de longitud de onda y absorbancia
    df = pd.read_csv(
        StringIO("\n".join(lineas[fila_datos:])),
        skipinitialspace=True
    )
    df.columns = df.columns.str.strip()

    df["nm"] = pd.to_numeric(df["nm"], errors="coerce")
    df["Abs"] = pd.to_numeric(df["Abs"], errors="coerce")
    df = df.dropna(subset=["nm", "Abs"]).sort_values("nm")

    # Seleccionar solamente los datos dentro del rango escogido
    datos = df[df["nm"].between(x_min, x_max)]

    if datos.empty:
        print(f"Omitido: {archivo.name} no tiene datos en ese rango.")
        continue

    # Crear el gráfico
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.plot(datos["nm"], datos["Abs"], linewidth=1.5)

    ax.set_xlim(x_min, x_max)
    ax.set_xlabel("Wavelength (nm)")
    ax.set_ylabel("Absorbance")
    ax.set_title(f"{archivo.stem} - UV-Vis Spectrum")
    ax.grid(True, alpha=0.3)

    ax.text(
        0.02, 0.98,
        f"Rango mostrado: {x_min:g}–{x_max:g} nm\n"
        f"Paso: {metadata.get('Scan Interval', 'N/D')} nm",
        transform=ax.transAxes,
        va="top",
        bbox=dict(
            boxstyle="round",
            facecolor="white",
            edgecolor="gray",
            alpha=0.85
        )
    )

    fig.tight_layout()

    ruta_salida = carpeta_salida / f"{archivo.stem}.png"
    fig.savefig(ruta_salida, dpi=300)
    plt.close(fig)

    print(f"Guardado: {ruta_salida}")
