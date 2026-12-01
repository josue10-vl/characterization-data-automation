"""
Extrae el máximo del pico (280-310 nm) restando una línea base promedio de dos zonas (200-250 y 350-400 nm).

Entrada: carpeta con .txt/.TXT
Salida:  máximos corregidos en consola

Antes de usarlo cambia las rutas de carpeta al inicio del script.
"""
import os
import numpy as np

# ---- CONFIG ----
folder_path = "C:/Yachay/Octavo/Nanobio/Proyect/WEIGHT"

# Rango del pico
peak_min = 280
peak_max = 310

# Rangos de baseline (dos zonas)
baseline1_min = 200
baseline1_max = 250

baseline2_min = 350
baseline2_max = 400

file_names = []
max_values_corrected = []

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
                print(f"WARNING: No header in {file}")
                continue

            data = np.loadtxt(full_path, delimiter=',', skiprows=header_idx + 1)
            x = data[:, 0]
            y = data[:, 1]

            # ---- MÁSCARAS ----
            peak_mask = (x >= peak_min) & (x <= peak_max)

            base1_mask = (x >= baseline1_min) & (x <= baseline1_max)
            base2_mask = (x >= baseline2_min) & (x <= baseline2_max)

            if np.sum(peak_mask) == 0 or np.sum(base1_mask) == 0 or np.sum(base2_mask) == 0:
                print(f"WARNING: Missing data in {file}")
                continue

            # ---- CÁLCULOS ----
            peak_max_val = np.max(y[peak_mask])

            baseline_values = np.concatenate((y[base1_mask], y[base2_mask]))
            baseline_mean = np.mean(baseline_values)

            corrected_value = peak_max_val - baseline_mean

            # ---- GUARDAR ----
            file_names.append(file)
            max_values_corrected.append(corrected_value)

        except Exception as e:
            print(f"ERROR in {file}: {e}")

# ---- OUTPUT ----
print("\n--- Corrected Results ---")
for name, val in zip(file_names, max_values_corrected):
    print(f"{name}: {val}")

print("\nFile names:", file_names)
print("Corrected max values:", max_values_corrected)
