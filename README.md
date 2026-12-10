<div align="center">

# 🎬 AUDITORÍA DE STREAMING GLOBAL 360°
### Análisis de Audiencia, Storytelling con Datos y Dashboard Animado en Python 📊

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Seaborn](https://img.shields.io/badge/Seaborn-Statistical_Viz-4C72B0?style=for-the-badge&logo=python&logoColor=white)](https://seaborn.pydata.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-FuncAnimation_16:9-11557C?style=for-the-badge&logo=plotly&logoColor=white)](https://matplotlib.org/)
[![License](https://img.shields.io/badge/License-MIT-00C853?style=for-the-badge)](LICENSE)

<br/>

![Portada — Auditoría de Streaming Global 360°](assets/portada_auditoria_streaming_360.png)

> **Autor:** Ing. Juancito Peña · Data Analytics & Visualization  
> **Propósito:** Transformar **14,999 sesiones globales (`56.45M` horas vistas)** en un **Dashboard Panorámico 16:9** (estático HD + animado en GIF) y una **suite de 4 visualizaciones individuales especializadas** que responden **qué**, **cuándo**, **dónde** y **desde qué pantalla** consume la audiencia mundial.

</div>

---

## 📊 Resumen Ejecutivo de KPIs (Cifras Verificadas del Dataset)

| Métrica Clave | Valor Real | Insight Ejecutivo |
| :--- | :---: | :--- |
| **🎞️ Sesiones Analizadas** | **14,999** | Base transaccional granular (`2_Streaming_Global`) |
| **⏱️ Volumen Total de Consumo** | **56.45M horas** | Distribuido en 5 géneros y 5 tipos de pantalla |
| **🌍 Cobertura Geográfica** | **17 países** | El Top 3 concentra el **51.8%** y el Top 10 el **89.2%** global |
| **📺 Pantalla Dominante** | **Smart TV (53.6%)** | **30.28M horas**, más del doble que Móvil (`23.2%`) |
| **⏰ Prime Time Global** | **20:00 hrs (8:00 PM)** | Pico simultáneo en todos los géneros (`Acción: 3.81M`, `Sci-Fi: 3.66M`) |
| **🔥 Pico Semanal Absoluto** | **Sábado · Acción** | **3,400 mil horas**, con relevo a **Ciencia Ficción** el domingo (`3,100k`) |

---

## 📑 Tabla de Contenidos

1. [🎯 Planteamiento del Problema](#-planteamiento-del-problema)
2. [📂 Set de Datos (3 Hojas), EDA y Capturas de Datos](#-set-de-datos-3-hojas-eda-y-capturas-de-datos)
3. [🖼️ Galería Analítica: 4 Gráficos Separados por Tipo de Visualización](#️-galería-analítica-4-gráficos-separados-por-tipo-de-visualización)
   - [1️⃣ Mapa de Calor (Heatmap) — Consumo Semanal por Género](#1️⃣-mapa-de-calor-heatmap--consumo-semanal-por-género)
   - [2️⃣ Gráfico de Líneas (Serie Temporal) — Evolución Horaria y Prime Time](#2️⃣-gráfico-de-líneas-serie-temporal--evolución-horaria-y-prime-time)
   - [3️⃣ Gráfico de Barras Verticales — Ranking por Dispositivo](#3️⃣-gráfico-de-barras-verticales--ranking-por-dispositivo)
   - [4️⃣ Gráfico de Barras Horizontales — Top 10 Audiencia Global](#4️⃣-gráfico-de-barras-horizontales--top-10-audiencia-global)
4. [🎞️ Dashboard Animado 360° (16:9 GIF)](#-dashboard-animado-360-169-gif)
5. [📁 Estructura del Proyecto](#-estructura-del-proyecto)
6. [🛠️ Stack Tecnológico](#-stack-tecnológico)
7. [⚙️ Instalación y Ejecución](#️-instalación-y-ejecución)
8. [🧩 Anatomía del Código por Bloques](#-anatomía-del-código-por-bloques)
9. [🚀 Matriz de Decisiones Estratégicas](#-matriz-de-decisiones-estratégicas)

---

## 🎯 Planteamiento del Problema

Las plataformas de **streaming bajo demanda (OTT)** generan millones de eventos de reproducción cada día. Al analizar únicamente tablas planas en Excel, los equipos de programación, producto y marketing enfrentan tres puntos ciegos críticos:

* ❌ **Ceguera de programación semanal:** No es evidente qué género domina cada día ni en qué jornada ocurre el relevo de preferencia de la audiencia.
* ❌ **Desperdicio de presupuesto en estrenos:** Lanzar títulos insignia fuera de la **ventana de máxima concurrencia (Prime Time)** reduce el alcance inicial y la retención.
* ❌ **Falta de priorización geográfica y de hardware:** Sin cruzar **horas vistas por país, región y dispositivo**, se asigna el mismo presupuesto a mercados o pantallas de bajo retorno.

---

## 📂 Set de Datos (3 Hojas), EDA y Capturas de Datos

El proyecto se alimenta del libro multi-hoja **`Auditoria_Streaming_Global_360.xlsx`**, estructurado en **3 hojas complementarias** con consistencia total entre el consolidado semanal (`56,450k` horas) y el detalle transaccional (`56.45M` horas):

| Hoja de Excel | Dimensiones | Calidad de Datos | Contenido y Propósito Analítico |
| :--- | :---: | :---: | :--- |
| **`1_Matriz_Semanal`** | `5 géneros × 7 días` | `0` nulos en matriz | Tabla cruzada de consumo semanal por género (`Lunes` a `Domingo`) en miles de horas. |
| **`2_Streaming_Global`** | `14,999 filas × 9 cols` | `0` nulos (`100%` completa) | Registro transaccional granular por sesión (`ID_Sesion`, `Dia_Semana`, `Hora_Inicio`, `Genero`, `Horas_Vistas`, `Dispositivo`, `Pais`, `Region`, `Retencion_Pct`). |
| **`3_Resumen_Paises`** | `17 países × 6 cols` | `0` nulos (`100%` completa) | Consolidado geográfico con sesiones totales, horas vistas totales/miles y `Retencion_Promedio_Pct`. |

### 🔬 Análisis Exploratorio de Datos (EDA) — Estadísticas Descriptivas

| Variable (`2_Streaming_Global`) | Mínimo | Media | Mediana | Máximo | Lectura Analítica |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`Horas_Vistas` (por sesión)** | `284.33` | `3,763.58` | `3,126.64` | `25,467.78` | Distribución asimétrica positiva (media > mediana), impulsada por sesiones de alto impacto en Prime Time y Smart TV. |
| **`Retencion_Pct` (%)** | `35.0%` | `70.9%` | `71.0%` | `100.0%` | Retención sumamente estable y simétrica (~71% promedio), consistente entre los 17 mercados (`70.1%`–`72.6%`). |

### 📸 Capturas Visuales de las 3 Hojas del Dataset

#### 1️⃣ Hoja 1: `1_Matriz_Semanal` (Matriz Semanal + Totales)
![Captura Hoja 1 — 1_Matriz_Semanal](assets/dataset_hoja1_matriz_semanal.png)

#### 2️⃣ Hoja 2: `2_Streaming_Global` (Muestra Transaccional de 14,999 Sesiones)
![Captura Hoja 2 — 2_Streaming_Global](assets/dataset_hoja2_streaming_global.png)

#### 3️⃣ Hoja 3: `3_Resumen_Paises` (Consolidado Completo de 17 Países)
![Captura Hoja 3 — 3_Resumen_Paises](assets/dataset_hoja3_resumen_paises.png)

---

## 🖼️ Galería Analítica: 4 Gráficos Separados por Tipo de Visualización

Para facilitar presentaciones ejecutivas, auditorías por área y lectura sin saturación visual, el dashboard 360° fue descompuesto en **4 gráficos individuales en alta resolución (180 DPI)** generados automáticamente por [`generar_visuales.py`](generar_visuales.py).

---

### 1️⃣ Mapa de Calor (`Heatmap`) — Consumo Semanal por Género

![Gráfico 1 — Mapa de Calor Semanal por Género](assets/01_heatmap_semanal_generos.png)

* **Tipo de gráfico:** Mapa de Calor Matricial (`seaborn.heatmap`) con escala secuencial `Purples` y marcos vectoriales (`matplotlib.patches.Rectangle`).
* **¿Por qué este gráfico?** Es el formato óptimo para cruzar **dos variables categóricas** (`Género` × `Día de la Semana`) y detectar al instante concentraciones extremas mediante intensidad cromática.
* **Qué revela el análisis:**
  * **🟡 Viernes · Acción (`2,800k` horas):** Marca el inicio del pico de fin de semana.
  * **🩷 Sábado · Acción (`3,400k` horas):** Máximo absoluto de toda la semana.
  * **🔵 Domingo · Ciencia Ficción (`3,100k` horas):** Se produce un relevo claro de audiencia hacia *Ciencia Ficción*, superando a *Acción*.
  * **📉 Documentales:** Mantiene el consumo más bajo y plano de lunes a domingo.
* **Decisión sugerida:** Estrenar blockbusters de **Acción** viernes/sábado y reservar los domingos para lanzamientos de **Ciencia Ficción**.

---

### 2️⃣ Gráfico de Líneas (`Lineplot` / Serie Temporal) — Evolución Horaria y Prime Time

![Gráfico 2 — Evolución Horaria y Pico Prime Time](assets/02_evolucion_horaria_prime_time.png)

* **Tipo de gráfico:** Serie Temporal Multi-línea (`seaborn.lineplot`) con marcadores circulares, banda sombreada de **Prime Time (`19:00–21:00`)** y línea de referencia vertical (`axvline`) a las `20:00`.
* **¿Por qué este gráfico?** Permite visualizar **tendencias continuas en el tiempo**, comparar pendientes entre géneros y ubicar el punto exacto de convergencia máxima.
* **Qué revela el análisis:**
  * **⏰ Convergencia a las `20:00` hrs (8:00 PM):** Los tres géneros alcanzan simultáneamente su máximo diario: **Acción (`3.81M`)**, **Ciencia Ficción (`3.66M`)** y **Documentales (`1.48M`)**.
  * **📉 Caída post-Prime Time:** A partir de las `21:00` hrs el consumo desciende de forma pronunciada en todos los segmentos.
* **Decisión sugerida:** Programar notificaciones push, campañas en redes y estrenos en vivo entre las **19:30 y 20:00 hrs** para capturar la cresta de audiencia.

---

### 3️⃣ Gráfico de Barras Verticales (`Bar Chart`) — Ranking por Dispositivo

![Gráfico 3 — Consumo Global por Dispositivo](assets/03_consumo_por_dispositivo.png)

* **Tipo de gráfico:** Barras Verticales (`matplotlib.axes.Axes.bar`) con codificación de énfasis (líder en **dorado `#ffbe0b`**, resto en **púrpura `#7b2cbf`**) y doble etiqueta (`Millones` + `% Share`).
* **¿Por qué este gráfico?** Ideal para comparar **pocas categorías discretas (5 dispositivos)** ordenadas de mayor a menor, resaltando la brecha entre el líder y los seguidores.
* **Qué revela el análisis:**
  * **🥇 Smart TV:** **30.28M horas (`53.6%`)** — concentra más de la mitad de todo el consumo mundial.
  * **🥈 Móvil:** **13.12M horas (`23.2%`)** — segundo canal relevante, clave para consumo en tránsito.
  * **🥉 Laptop (`6.91M` · `12.2%`), Tablet (`3.72M` · `6.6%`) y Consola (`2.42M` · `4.3%`)** completan el `23.1%` restante.
* **Decisión sugerida:** Priorizar inversión UX/UI, streaming **4K/HDR**, audio envolvente y trailers interactivos en **Smart TV**, manteniendo una experiencia ágil de descarga offline en **Móvil**.

---

### 4️⃣ Gráfico de Barras Horizontales (`Horizontal Bar Chart`) — Top 10 Audiencia Global

![Gráfico 4 — Top 10 Audiencia Global por País y Región](assets/04_top10_paises_audiencia_global.png)

* **Tipo de gráfico:** Barras Horizontales (`matplotlib.axes.Axes.barh`) con **jerarquía cromática tipo podio** (**#1 Rosa Neón `#ff006e`**, **#2–#3 Dorado `#ffbe0b`**, **#4–#10 Azul Eléctrico `#3a86ff`**) y etiquetas enriquecidas con siglas regionales (`NA`, `SA`, `EU`, `Asia`).
* **¿Por qué este gráfico?** Cuando existen **10 categorías con nombres largos**, la orientación horizontal evita textos rotados, mejora la legibilidad y facilita comparar el ranking de arriba hacia abajo.
* **Qué revela el análisis:**
  * **🥇 #1 Estados Unidos (`NA`):** **17.22M horas (`30.5%`)** — casi un tercio de la audiencia global.
  * **🥈 #2 Brasil (`SA`):** **6.84M horas (`12.1%`)** y **🥉 #3 Reino Unido (`EU`):** **5.19M horas (`9.2%`)**.
  * **🌎 Concentración:** El **Top 3** aporta el **51.8%** del consumo total, y el **Top 10** (completado por *México, India, Corea del Sur, Alemania, España, Japón y Francia*) concentra el **89.2%**.
* **Decisión sugerida:** Focalizar doblajes prioritarios, alianzas locales y pauta publicitaria en el podio global (**EE. UU., Brasil, Reino Unido**) y acelerar retención en mercados clave en crecimiento (**México e India**).

---

## 🎞️ Dashboard Animado 360° (16:9 GIF)

Además de las láminas estáticas de alta resolución, `main.py` renderiza una **animación progresiva sincronizada** en los 4 paneles usando `matplotlib.animation.FuncAnimation` y `Pillow`:

![Dashboard Animado — Auditoría de Streaming Global 360°](dashboard_impacto_streaming_16_9_negro.gif)

---

## 📁 Estructura del Proyecto

```text
auditoria__streaming__global__360__python/
├── assets/
│   ├── portada_auditoria_streaming_360.png       # Portada ejecutiva HD 16:9
│   ├── 01_heatmap_semanal_generos.png            # Gráfico 1: Mapa de Calor
│   ├── 02_evolucion_horaria_prime_time.png       # Gráfico 2: Serie Horaria
│   ├── 03_consumo_por_dispositivo.png            # Gráfico 3: Barras Verticales
│   ├── 04_top10_paises_audiencia_global.png      # Gráfico 4: Barras Horizontales
│   ├── dataset_hoja1_matriz_semanal.png          # Captura visual Hoja 1 Excel
│   ├── dataset_hoja2_streaming_global.png        # Captura visual Hoja 2 Excel
│   └── dataset_hoja3_resumen_paises.png          # Captura visual Hoja 3 Excel
├── Auditoria_Streaming_Global_360.xlsx           # Dataset multi-hoja (3 hojas)
├── main.py                                       # Dashboard 2x2 animado (.gif)
├── generar_visuales.py                           # Generador de portada + 4 gráficos HD
├── generar_capturas_dataset.py                   # Generador de capturas de las 3 hojas + EDA
├── dashboard_impacto_streaming_16_9_negro.gif    # Animación exportada del dashboard
├── Presentacion_Auditoria_Streaming_NeoBrutalista-v2.pptx
├── requirements.txt                              # Dependencias reproducibles
├── LICENSE                                       # Licencia MIT
└── README.md
```

---

## 🛠️ Stack Tecnológico

| Tecnología | Versión | Rol en el Proyecto |
| :--- | :---: | :--- |
| **🐍 Python** | `3.10+` | Motor principal de procesamiento y automatización. |
| **🐼 Pandas** | `2.0+` | Ingesta de Excel (`openpyxl`), limpieza de tipos y agregaciones. |
| **🔢 NumPy** | `1.26+` | Soporte numérico y operaciones vectorizadas. |
| **📊 Seaborn** | `0.13+` | Mapa de calor (`heatmap`) y curvas estadísticas (`lineplot`). |
| **🎨 Matplotlib** | `3.8+` | `GridSpec` 16:9, anotaciones vectoriales (`patches`) y `FuncAnimation`. |
| **🎞️ Pillow** | `10.0+` | Exportación del dashboard animado a `.gif`. |
| **📗 OpenPyXL** | `3.1+` | Lectura nativa de libros `.xlsx`. |

---

## ⚙️ Instalación y Ejecución

### 1️⃣ Clonar el repositorio
```bash
git clone https://github.com/JUANCITOPENA/auditoria__streaming__global__360__python.git
cd auditoria__streaming__global__360__python
```

### 2️⃣ Crear y activar el entorno virtual (`venv`)
```bash
# Windows (PowerShell / CMD)
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Instalar dependencias
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4️⃣ Ejecutar los scripts
* **Generar la portada HD y los 4 gráficos individuales en `assets/`:**
  ```bash
  python generar_visuales.py
  ```
* **Generar las 3 capturas visuales de las hojas del Excel y estadísticas EDA:**
  ```bash
  python generar_capturas_dataset.py
  ```
* **Ejecutar el Dashboard Animado 360° interactivo y exportar el `.gif`:**
  ```bash
  python main.py
  ```

---

## 🧩 Anatomía del Código por Bloques (`main.py`)

* **`BLOQUE 0` — Importación de Librerías:** Carga `pandas`, `numpy`, `seaborn`, `matplotlib`, `patches` y `FuncAnimation`.
* **`BLOQUE 1` — Ingesta y Transformación:** Lee ambas hojas del Excel, sanea valores numéricos y calcula los rankings en millones (`1e6`) y etiquetas regionales (`map_reg`).
* **`BLOQUE 2` — Lienzo Panorámico 16:9:** Configura `dark_background`, fondo `#0f0c29` y una cuadrícula asimétrica `GridSpec(2, 2)`.
* **`BLOQUE 3` — Panel 1 (Heatmap Semanal):** Dibuja la matriz `Purples` con separadores de miles y añade los 3 marcos vectoriales de resaltado.
* **`BLOQUE 4` — Panel 2 (Serie Horaria):** Filtra los géneros principales y marca el umbral crítico de las `20:00` hrs.
* **`BLOQUE 5` — Panel 3 (Dispositivos):** Construye el gráfico de barras verticales destacando al líder en amarillo dorado (`#ffbe0b`).
* **`BLOQUE 6` — Panel 4 (Top 10 Países):** Ordena horizontalmente el Top 10 aplicando colores jerárquicos de podio (`#ff006e`, `#ffbe0b`, `#3a86ff`).
* **`BLOQUE 7` — Motor de Animación:** Interpola progresivamente textos, curvas y alturas/anchos de barras fotograma a fotograma sin redibujar los ejes, exportando el `.gif` final.

---

## 🚀 Matriz de Decisiones Estratégicas

| Área | Evidencia del Dashboard | Acción Inmediata |
| :--- | :--- | :--- |
| **🎬 Programación** | Acción lidera viernes (`2,800k`) y sábado (`3,400k`); Ciencia Ficción toma el relevo el domingo (`3,100k`). | Calendario diferenciado: Acción Vie–Sáb y Sci-Fi Dom a las **20:00 hrs**. |
| **📺 Producto / UX** | **Smart TV** concentra el **53.6%** (`30.28M` horas) del consumo global. | Priorizar roadmap 4K/HDR, navegación rápida en TV y previews automáticos. |
| **🌍 Marketing Global** | **EE. UU., Brasil y Reino Unido** suman el **51.8%** del consumo total. | Concentrar pauta, campañas de estreno y doblajes premium en el Top 3 + México/India. |
| **⏱️ Catálogo Nicho** | **Documentales** tiene su pico en `1.48M` a las `20:00` hrs, muy por debajo de Acción/Sci-Fi. | Evitar choque frontal en Prime Time; impulsar descubrimiento en tarde (`17:00–19:00`) y recomendaciones personalizadas. |

---

<p align="center">
  Desarrollado con 💜 y <b>Python</b> por <b>Ing. Juancito Peña</b> · Data Analytics & Visualization
</p>
