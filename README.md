# 🎬 AUDITORÍA DE STREAMING GLOBAL 360°: ANÁLISIS DE AUDIENCIA Y DASHBOARD ANIMADO EN PYTHON 📊

[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Seaborn](https://img.shields.io/badge/Seaborn-Statistical_Viz-4C72B0?style=for-the-badge&logo=python&logoColor=white)](https://seaborn.pydata.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-FuncAnimation_16:9-11557C?style=for-the-badge&logo=plotly&logoColor=white)](https://matplotlib.org/)
[![License](https://img.shields.io/badge/License-MIT-00C853?style=for-the-badge)](LICENSE)

> **Repositorio sugerido:** `auditoria__streaming__global__360__python`  
> **Autor:** Ing. Juancito Peña  
> **Objetivo:** Transformar **15,000 registros globales** de reproducción en un **Dashboard Panorámico 16:9 animado** que revela **qué**, **cuándo**, **dónde** y **desde qué dispositivo** consume la audiencia mundial.

---

## 📑 TABLA DE CONTENIDOS

1. [🎯 Planteamiento del Problema y Narrativa de Negocio](#-planteamiento-del-problema-y-narrativa-de-negocio)
2. [💡 Solución Implementada y Arquitectura Visual](#-solución-implementada-y-arquitectura-visual)
3. [📂 Descripción del Set de Datos (`Auditoria_Streaming_Global_360.xlsx`)](#-descripción-del-set-de-datos-auditoria_streaming_global_360xlsx)
4. [🔬 Análisis Exploratorio de Datos (EDA) y Hallazgos Clave](#-análisis-exploratorio-de-datos-eda-y-hallazgos-clave)
5. [🛠️ Stack Tecnológico](#-stack-tecnológico)
6. [⚙️ Instalación, Entorno Virtual y Ejecución](#-instalación-entorno-virtual-y-ejecución)
7. [🧩 Anatomía del Código por Bloques](#-anatomía-del-código-por-bloques)
8. [📸 Capturas de Pantalla del Código y Dashboard](#-capturas-de-pantalla-del-código-y-dashboard)
9. [🚀 Decisiones Estratégicas Recomendadas](#-decisiones-estratégicas-recomendadas)

---

## 🎯 Planteamiento del Problema y Narrativa de Negocio

Las plataformas de **streaming bajo demanda (OTT)** generan millones de eventos de reproducción diariamente. Sin embargo, los equipos de contenido y marketing suelen enfrentarse a tres obstáculos críticos al analizar tablas planas en Excel:

* ❌ **Ceguera de programación semanal:** No es evidente a simple vista qué género domina cada día de la semana ni en qué momento ocurre el cambio de preferencia de la audiencia.
* ❌ **Desperdicio de presupuesto en estrenos:** Lanzar producciones insignia fuera de la **ventana horaria de máxima concurrencia (Prime Time)** reduce el impacto inicial y la tasa de retención.
* ❌ **Falta de priorización geográfica y de dispositivos:** Sin cruzar las **horas vistas por país, región y pantalla**, se invierte por igual en mercados o dispositivos de bajo retorno.

---

## 💡 Solución Implementada y Arquitectura Visual

Se desarrolló un **pipeline automatizado de análisis y visualización en Python** que ingesta directamente el libro de Excel multi-hoja, limpia y agrega las métricas clave en millones de horas y renderiza un **Dashboard 360° en formato panorámico 16:9 (`2400 × 1350 px` a 150 DPI)** con animación progresiva exportable a `.gif`:

1. **🟦 Panel 1 (Arriba Izquierda) — Mapa de Calor Semanal (`Heatmap`):** Cruza los **5 géneros principales** contra los **7 días de la semana**, resaltando automáticamente las **3 celdas de máximo impacto** con marcos vectoriales de color.
2. **📈 Panel 2 (Arriba Derecha) — Evolución Horaria y Pico Prime Time:** Analiza el comportamiento hora por hora sobre **15,000 sesiones**, trazando una línea de alerta dorada exactamente a las **20:00 hrs (8:00 PM)**.
3. **📺 Panel 3 (Abajo Izquierda) — Consumo por Dispositivo:** Ranking vertical que identifica la pantalla dominante (**Smart TV**) frente a dispositivos móviles y de escritorio.
4. **🌎 Panel 4 (Abajo Derecha) — Top 10 Audiencia Global:** Ranking horizontal con jerarquía cromática tipo podio (**#1 Rosa Neón**, **#2–#3 Dorado**, **#4–#10 Azul Eléctrico**) enriquecido con siglas regionales (`NA`, `SA`, `EU`, `Asia`).

---

## 📂 Descripción del Set de Datos (`Auditoria_Streaming_Global_360.xlsx`)

El proyecto utiliza un libro de Excel estructurado en **dos hojas complementarias**:

| Hoja de Excel | Registros | Estructura | Propósito Analítico |
| :--- | :---: | :--- | :--- |
| **`1_Matriz_Semanal`** | **5 filas × 7 cols** | Tabla cruzada (`Genero` vs. `Lunes`–`Domingo`) | Consumo semanal consolidado expresado en **miles de horas vistas**. |
| **`2_Streaming_Global`** | **15,000 sesiones** | Tabla transaccional granular | Registro detallado por sesión con variables de tiempo, género, dispositivo, país y región. |

### 📋 Diccionario de Variables Principales (`2_Streaming_Global`)

* **`Genero`:** Categoría del contenido reproducido (*Acción, Ciencia Ficción, Comedia, Drama, Documentales*).
* **`Hora_Inicio`:** Franja horaria de inicio de la sesión (`12:00` a `23:00`).
* **`Dispositivo`:** Hardware utilizado (*Smart TV, Móvil, Laptop, Tablet, Consola*).
* **`Pais` y `Region`:** Ubicación geográfica del espectador agrupada en regiones globales (*Norteamérica, Sudamérica, Europa, Asia, Centroamérica y Caribe, Oceanía*).
* **`Horas_Vistas`:** Duración total consumida en la sesión, transformada a **Millones (`1e6`)** en el pipeline.

---

## 🔬 Análisis Exploratorio de Datos (EDA) y Hallazgos Clave

Tras ejecutar el procesamiento y limpieza de tipos (`pd.to_numeric`), el **EDA** reveló cuatro patrones determinantes:

### 1️⃣ Comportamiento Semanal por Género (`1_Matriz_Semanal`)
* **🔥 Pico Máximo Absoluto:** **Acción** el **Sábado** lidera toda la semana con **3,400 mil horas**, precedido por el **Viernes** con **2,800 mil horas**.
* **🔄 Relevo Dominical:** El **Domingo**, la audiencia migra hacia **Ciencia Ficción**, que alcanza **3,100 mil horas** y supera a *Acción*.
* **📉 Consumo Base:** **Documentales** mantiene el volumen más bajo y estable de lunes a domingo.

### 2️⃣ Dinámica Horaria (`Hora_Inicio`)
* **⏰ Explosión a las 8:00 PM (`20:00`):** Todos los géneros convergen en su **pico máximo diario simultáneo** a las **20:00 hrs**, liderados por **Acción** y **Ciencia Ficción**, seguidos de una caída pronunciada a partir de las `21:00`.

### 3️⃣ Dominio por Tipo de Pantalla (`Dispositivo`)
* **🏆 Líder Indiscutible:** **Smart TV** encabeza el consumo global en millones de horas, duplicando ampliamente al segundo lugar (**Móvil**), seguido por **Laptop**, **Tablet** y **Consola**.

### 4️⃣ Concentración Geográfica (`Top 10 Países`)
* **🥇 Mercado #1 Mundial:** **Estados Unidos (`NA`)** lidera el ranking global, escoltado en el podio por **Brasil (`SA`)** en segundo lugar y **Reino Unido (`EU`)** en tercero, seguidos por **México (`NA`)**, **India (`Asia`)** y **Corea del Sur (`Asia`)**.

---

## 🛠️ Stack Tecnológico

| Tecnología | Versión Recomendada | Rol en el Proyecto |
| :--- | :---: | :--- |
| **🐍 Python** | `3.10+` / `3.12` | Lenguaje núcleo de ejecución, automatización y control de flujo. |
| **🐼 Pandas** | `2.0+` | Ingesta de Excel (`openpyxl`), limpieza de tipos y agrupaciones (`groupby`). |
| **🔢 NumPy** | `1.26+` | Soporte numérico para operaciones vectorizadas y arreglos. |
| **📊 Seaborn** | `0.13+` | Construcción estadística del Mapa de Calor (`heatmap`) y curvas (`lineplot`). |
| **🎨 Matplotlib** | `3.8+` | Rejilla `GridSpec` 16:9, recuadros `patches.Rectangle` y motor `FuncAnimation`. |
| **🎞️ Pillow** | `10.0+` | Renderizado y exportación portátil de la animación a formato **`.gif`**. |
| **📗 OpenPyXL** | `3.1+` | Motor lector subyacente para archivos `.xlsx` en Pandas. |

---

## ⚙️ Instalación, Entorno Virtual y Ejecución

Sigue estos pasos en tu terminal para replicar el proyecto en un entorno aislado y limpio:

### 1️⃣ Clonar el repositorio
```bash
git clone https://github.com/tu-usuario/auditoria__streaming__global__360__python.git
cd auditoria__streaming__global__360__python
```

### 2️⃣ Crear y activar el entorno virtual (`venv`)

* **En Windows (PowerShell / CMD):**
```bash
python -m venv venv
venv\Scripts\activate
```

* **En macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Instalar las librerías necesarias
```bash
pip install --upgrade pip
pip install pandas numpy seaborn matplotlib pillow openpyxl
```

*(Opcional: si utilizas archivo `requirements.txt`, ejecuta `pip install -r requirements.txt`)*

### 4️⃣ Ejecutar el script principal
Asegúrate de que el archivo **`Auditoria_Streaming_Global_360.xlsx`** esté en la misma carpeta raíz que el script:
```bash
python auditoria_streaming_global_360.py
```

> **📤 Salida generada:** El programa abrirá la ventana interactiva en resolución **16:9** y exportará automáticamente el archivo **`dashboard_streaming_global_16_9.gif`** a 3 FPS.

---

## 🧩 Anatomía del Código por Bloques

El script está diseñado de forma modular en **8 bloques** para facilitar su mantenimiento y explicación didáctica:

* **`BLOQUE 0` — Importación de Librerías:** Carga `pandas`, `numpy`, `seaborn`, `matplotlib`, `patches` y `FuncAnimation`.
* **`BLOQUE 1` — Ingesta y Transformación:** Lee ambas hojas del Excel, sanea valores numéricos y calcula los rankings en millones (`1e6`) y etiquetas regionales (`map_reg`).
* **`BLOQUE 2` — Lienzo Panorámico 16:9:** Configura `dark_background`, fondo `#0f0c29` y una cuadrícula asimétrica `GridSpec(2, 2)`.
* **`BLOQUE 3` — Panel 1 (Heatmap Semanal):** Dibuja la matriz `Purples` con separadores de miles y añade los 3 marcos vectoriales de resaltado.
* **`BLOQUE 4` — Panel 2 (Serie Horaria):** Filtra los géneros principales y marca el umbral crítico de las `20:00` hrs.
* **`BLOQUE 5` — Panel 3 (Dispositivos):** Construye el gráfico de barras verticales destacando al líder en amarillo dorado (`#ffbe0b`).
* **`BLOQUE 6` — Panel 4 (Top 10 Países):** Ordena horizontalmente el Top 10 aplicando colores jerárquicos de podio (`#ff006e`, `#ffbe0b`, `#3a86ff`).
* **`BLOQUE 7` — Motor de Animación:** Interpola progresivamente textos, curvas y alturas/anchos de barras fotograma a fotograma sin redibujar los ejes, exportando el `.gif` final.

---

## 📸 Capturas de Pantalla del Código y Dashboard

> *Nota: Coloca tus imágenes dentro de la carpeta `assets/` del repositorio para que se visualicen automáticamente en GitHub.*

### 💻 Vista del Código Estructurado por Bloques
```markdown
![Captura del Código Python](assets/captura_codigo_bloques.png)
```

### 📊 Resultado Final — Dashboard Animado 360° (16:9)
```markdown
![Dashboard Streaming Global 360](dashboard_streaming_global_16_9.gif)
```

---

## 🚀 Decisiones Estratégicas Recomendadas

Con base en la evidencia visual generada por el dashboard, se proponen **4 acciones inmediatas**:

1. **🎬 Calendario de Estrenos:** Programar los lanzamientos de **Acción** los **viernes y sábados a las 8:00 PM**, y reservar los **domingos a las 8:00 PM** para estrenos de **Ciencia Ficción**.
2. **📺 Optimización de Experiencia Smart TV:** Priorizar la interfaz, trailers interactivos y calidad 4K/HDR en **Smart TV**, al ser el dispositivo con mayor volumen de horas vistas.
3. **🌍 Campañas Regionales Focalizadas:** Concentrar la pauta publicitaria y doblajes prioritarios en el podio global (**Estados Unidos, Brasil y Reino Unido**) y en mercados clave de habla hispana (**México**).
4. **⏱️ Reubicación de Documentales:** Evitar competir con documentales en el bloque de las `20:00` hrs y posicionarlos en franjas de tarde (`17:00`–`19:00`) o recomendaciones personalizadas.

---

<p align="center">
  Desarrollado con 💜 y <b>Python</b> por <b>Ing. Juancito Peña</b> · Data Analytics & Visualization
</p>
