"""
Recorre todos los espectros de una carpeta y extrae la absorbancia máxima dentro de un rango de nm.

Entrada: carpeta con .txt/.TXT; rango x_min/x_max por consola
Salida:  lista de archivos y máximos en consola (lista para pegar en otro script)

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import os
import numpy as np

# Config
folder_path = "C:/Yachay/Octavo/Nanobio/Proyect/PH"
x_min = float(input("X range min: "))
x_max = float(input("X range max: "))

file_names = []
max_values = []

for file in sorted(os.listdir(folder_path)):
    if file.endswith('.TXT') or file.endswith('.txt'):
        full_path = os.path.join(folder_path, file)
        try:
            with open(full_path, 'r') as f:
                lines = f.readlines()

            header_idx = None
            for i, line in enumerate(lines):
                if line.strip().lower().startswith('nm'):
                    header_idx = i
                    break

            if header_idx is None:
                print(f"  WARNING: Could not find 'nm,Abs' header in {file}, skipping.")
                continue

            data = np.loadtxt(full_path, delimiter=',', skiprows=header_idx + 1)
            x = data[:, 0]
            y = data[:, 1]

            mask = (x >= x_min) & (x <= x_max)
            y_filtered = y[mask]

            if len(y_filtered) == 0:
                print(f"  WARNING: No data in range for {file}, skipping.")
                continue

            file_names.append(file)
            max_values.append(np.max(y_filtered))

        except Exception as e:
            print(f"  ERROR reading {file}: {e}")

# Output
print("\n--- Results ---")
for name, val in zip(file_names, max_values):
    print(f"  {name}: {val}")

print("\nFile names:", file_names)
print("Max values:", max_values)
