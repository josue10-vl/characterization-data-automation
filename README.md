# Characterization Data Automation

Scripts en Python para **automatizar, visualizar y comparar** los archivos que salen de los equipos de caracterización de materiales. Están organizados **por técnica**: UV-Vis, Raman, FTIR y XRD.

Cada sesión en el laboratorio deja decenas de archivos `.txt` / `.csv`, uno por muestra. Graficarlos uno por uno en Origin o Excel toma horas. Estos scripts leen la carpeta completa, limpian los metadatos de cada equipo y generan las figuras listas para informes y papers: gráficas individuales, paneles apilados, comparaciones, curvas de calibración y ajustes.

Los escribí en Yachay Tech durante los proyectos de nanopartículas de plata (Ag nano-sponges / nano-foams), la adsorción de microplásticos (PET, PS) con nanopartículas magnéticas y los cursos de Estado Sólido y Nanobio.

## Estructura

```
characterization-data-automation/
├── UV-Vis/
│   ├── graficar/        # graficar en lote y superponer espectros
│   ├── extraer/         # máximos, mínimos y línea base de muchos espectros a la vez
│   ├── calibracion/     # curvas de calibración (lineal en log y exponencial)
│   ├── adsorcion/       # Qt, % de remoción, pH, ciclos de reúso, cinética
│   └── nanoparticulas/  # tamaño de Ag por la posición del pico SPR
├── Raman/               # lote, paneles apilados, normalizados, cuadrícula y offset
├── FTIR/                # lote y panel apilado
├── XRD/                 # lote, panel apilado y difractogramas digitalizados
└── requirements.txt
```

## Instalación

```bash
pip install -r requirements.txt
```

Requiere Python 3.9 o superior. Las librerías son numpy, pandas, matplotlib y scipy.

## Cómo se usan

1. Abre el script de la técnica que necesitas.
2. Cambia la variable `carpeta` (y `carpeta_salida` si existe) al inicio para que apunte a tus datos.
3. Ejecútalo con `python UV-Vis/graficar/graficar_lote.py`, por ejemplo.
4. Si el script lo pide, escribe en la consola los nombres de los archivos **sin extensión**, separados por coma. El orden en que los escribes es el orden en que salen en el panel.

Cada script tiene al inicio un bloque que explica qué hace, qué entrada espera y qué salida genera.

Las figuras usan un estilo tipo Origin: ticks hacia adentro, marco completo, sin grid y fuente Arial o serif. Se guardan entre 300 y 1200 dpi.

---

## UV-Vis

Formato esperado: `.txt` del espectrofotómetro con un bloque de metadatos y luego el encabezado `nm,Abs`. Algunos scripts también aceptan `.csv` con columnas `Wavelength` / `Absorbance`.

### `graficar/`: visualizar
| Script | Qué hace |
|---|---|
| `graficar_lote.py` | Grafica **todos** los espectros de una carpeta, un PNG por archivo, en el rango de nm que elijas. Detecta el encabezado y lee el paso de escaneo de los metadatos. |
| `comparar_espectros_txt.py` | Superpone los `.txt` que elijas en una sola gráfica, con la leyenda afuera. |
| `comparar_espectros_csv.py` | Lo mismo para `.csv` exportados con columnas Wavelength/Absorbance. |

### `extraer/`: sacar números de muchos espectros
| Script | Qué hace |
|---|---|
| `maximo_en_rango.py` | Absorbancia máxima de cada archivo dentro de un rango de nm. |
| `minimo_en_rango.py` | Absorbancia mínima de cada archivo (sirve para la línea base). |
| `maximo_con_baseline.py` | Máximo del pico menos el promedio de dos zonas de línea base. |

Imprimen listas listas para pegar en los scripts de `adsorcion/` y `calibracion/`.

### `calibracion/`
| Script | Qué hace |
|---|---|
| `curva_calibracion_exponencial.py` | Absorbancia vs. factor de dilución con ajuste exponencial y R². |
| `espectros_y_calibracion.py` | Espectros y curva de calibración en una figura de 2 paneles. |
| `calibracion_PET.py` | Espectros de PET y calibración A vs. log10([PET]). |
| `calibracion_PS.py` | Espectros de poliestireno y calibración A vs. log10([PS]). |
| `panel_PET_PS.py` | Panel 2x2 con PET y PS juntos. |

### `adsorcion/`
| Script | Qué hace |
|---|---|
| `porcentaje_remocion.py` | Porcentaje de cambio respecto a la absorbancia inicial. |
| `capacidad_adsorcion_Qt.py` | Qt = (C0 − Ct)·V/W vs. tiempo, con PEG y sin PEG. |
| `espectros_y_porcentaje_tiempo.py` | Dos grupos de espectros y el % de absorbancia vs. tiempo. |
| `ciclos_reuso.py` | Reúso del adsorbente por ciclos, con ajuste exponencial decreciente. |
| `efecto_pH_sigmoide.py` | Absorbancia vs. pH con ajuste sigmoide (pH50). |
| `eficiencia_vs_pH.py` | Eficiencia (%) vs. pH con ajuste gaussiano y gaussiano asimétrico. |
| `cinetica_por_masa.py` | Absorbancia vs. tiempo para tres masas, con pendiente y R². |
| `cinetica_por_masa_baseline.py` | Lo mismo, restando antes la línea base. |
| `panel_molienda.py` | Panel de 5 gráficas: tamaño, Ms, Mr, PET (%) y PEG-PET (%) vs. tiempo de molienda. |

### `nanoparticulas/`
| Script | Qué hace |
|---|---|
| `tamano_por_SPR.py` | Radio de nanopartículas de Ag a partir de λ del pico SPR. |
| `simular_pico_plata.py` | **Simulación ilustrativa** (no son datos medidos) del pico de Ag en ~420 nm. |

---

## Raman

Formato esperado: `.txt` separados por tabulación. Unos scripts esperan coma decimal (exportación en español) y `graficar_lote.py` espera punto decimal con metadatos `#`.

| Script | Qué hace |
|---|---|
| `graficar_lote.py` | Grafica **todos** los espectros de una carpeta, un PNG por archivo, ignorando los metadatos. |
| `panel_apilado.py` | Un espectro por fila, cada uno con su color y su leyenda. |
| `panel_normalizado.py` | Lo mismo, normalizado a [0, 1] para comparar formas de pico. |
| `panel_autoescala.py` | Escala Y ajustada solo a la zona visible (100–1500 cm⁻¹). |
| `cuadricula_subfiguras.py` | Cuadrícula a), b), c)… con las columnas que elijas; centra la última fila. |
| `comparar_offset.py` | Todos los espectros en un eje, apilados con desplazamiento vertical. |

## FTIR

Formato esperado: `.csv` con una fila de encabezado y las columnas número de onda / %T.

| Script | Qué hace |
|---|---|
| `graficar_lote.py` | Todos los espectros de una carpeta, eje invertido, con la posición de la leyenda elegida por archivo. |
| `panel_apilado.py` | Varios espectros apilados (4000–400 cm⁻¹). |

## XRD

Formato esperado: `.txt` separados por tabulación (2θ, intensidad).

| Script | Qué hace |
|---|---|
| `graficar_lote.py` | Todos los difractogramas de una carpeta, un PNG cada uno. |
| `panel_apilado.py` | Varios difractogramas apilados compartiendo el eje 2θ (5–80°). |
| `leer_digitalizado.py` | Grafica un difractograma digitalizado desde una imagen (x_pixel, intensidad). |

---

## Notas

- Las rutas de carpeta vienen escritas como en mi computadora (`C:/Yachay/...`). Cámbialas antes de ejecutar.
- En los scripts de ajuste, los puntos experimentales van dentro del código. Para tus muestras, reemplaza esos arreglos, por ejemplo con los números que imprimen los scripts de `extraer/`.

## Autor

Josué Vargas, Yachay Tech.
