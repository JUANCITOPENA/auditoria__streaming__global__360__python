# ==============================================================================
# BLOQUE 0: IMPORTACIÓN DE LIBRERÍAS Y DEPENDENCIAS DEL ECOSISTEMA
# ==============================================================================
# Propósito: Cargar las herramientas de manipulación tabular, cálculo numérico,
# visualización estadística y animación fotograma a fotograma.
# - pandas (pd): Lectura de hojas Excel (.xlsx), limpieza de datos y agrupaciones.
# - numpy (np): Operaciones vectorizadas y soporte matemático subyacente.
# - seaborn (sns): Gráficos estadísticos de alto nivel (Heatmap y Lineplot).
# - matplotlib.pyplot (plt): Gestión del lienzo 16:9, rejilla GridSpec y textos.
# - matplotlib.patches (patches): Primitivas geométricas para bordes de resaltado.
# - FuncAnimation: Controlador de animación exportable a GIF mediante Pillow.

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation


# ==============================================================================
# BLOQUE 1: INGESTA, LIMPIEZA Y CÁLCULO DE MÉTRICAS EJECUTIVAS
# ==============================================================================

# --- Sección 1.1: Carga de hojas desde Excel y saneamiento de tipos ---
# - archivo: Nombre del libro Excel con las fuentes del dashboard.
# - df_matriz: Lee las primeras 5 filas (nrows=5) de la hoja "1_Matriz_Semanal",
#   usando "Genero" como índice (index_col) para cruzar géneros vs. días.
# - apply(pd.to_numeric, errors="coerce").fillna(0).astype(int): Convierte todas las
#   celdas a números puros, reemplaza posibles nulos con 0 y castea a entero (int)
#   para garantizar compatibilidad total con el formato ',d' del mapa de calor.
# - df_detalle: Carga la base granular de sesiones globales ("2_Streaming_Global").

archivo = "Auditoria_Streaming_Global_360.xlsx"

df_matriz = pd.read_excel(archivo, sheet_name="1_Matriz_Semanal", nrows=5, index_col="Genero")
df_matriz = df_matriz.apply(pd.to_numeric, errors="coerce").fillna(0).astype(int)

df_detalle = pd.read_excel(archivo, sheet_name="2_Streaming_Global")

# --- Sección 1.2: Cálculo de KPIs Globales para la cinta superior ---
# - total_sesiones: Conteo total de registros analizados en df_detalle (14,999).
# - volumen_total_m: Suma global de 'Horas_Vistas' dividida entre 1e6 (56.45M).
# - total_paises: Número de mercados únicos mediante .nunique() (17 países).

total_sesiones = len(df_detalle)
volumen_total_m = df_detalle["Horas_Vistas"].sum() / 1e6
total_paises = df_detalle["Pais"].nunique()

# --- Sección 1.3: Consumo por Dispositivo (Millones y Participación %) ---
# - disp_horas: Agrupa por 'Dispositivo', suma horas en millones y ordena de mayor a menor.
# - disp_pct: Calcula el peso porcentual de cada pantalla sobre el volumen global total.

disp_horas = (df_detalle.groupby("Dispositivo")["Horas_Vistas"].sum() / 1e6).sort_values(ascending=False)
disp_pct = (disp_horas / volumen_total_m) * 100

# --- Sección 1.4: Ranking Top 10 Países con Abreviatura Regional ---
# - pais_resumen: Agrupa por 'Pais' y 'Region' conservando ambas columnas (as_index=False),
#   ordena descendentemente por horas vistas y extrae los 10 primeros (.head(10)).
# - pais_resumen["Horas_M"]: Columna métrica escalada a millones de horas.
# - map_reg: Diccionario para compactar nombres largos de región a siglas limpias.
# - pais_resumen["Etiqueta"]: Combina País + sigla regional fila por fila (axis=1).

pais_resumen = (
    df_detalle.groupby(["Pais", "Region"], as_index=False)["Horas_Vistas"]
    .sum()
    .sort_values(by="Horas_Vistas", ascending=False)
    .head(10)
)
pais_resumen["Horas_M"] = pais_resumen["Horas_Vistas"] / 1e6

map_reg = {
    "Norteamérica": "NA",
    "Sudamérica": "SA",
    "Centroamérica y Caribe": "CA/Caribe",
    "Europa": "EU",
    "Asia": "Asia",
    "Oceanía": "OC"
}
pais_resumen["Etiqueta"] = pais_resumen.apply(
    lambda r: f"{r['Pais']} ({map_reg.get(r['Region'], r['Region'])})", axis=1
)


# ==============================================================================
# BLOQUE 2: CONFIGURACIÓN DEL LIENZO EJECUTIVO 16:9 Y ENCABEZADO KPI
# ==============================================================================

# --- Sección 2.1: Estilo oscuro, dimensiones 16:9 y título principal ---
# - plt.style.use("dark_background"): Activa esquema oscuro global en Matplotlib.
# - figsize=(16, 9) y dpi=150: Proporción panorámica exacta (2400x1350 px efectivos).
# - fig.patch.set_facecolor("#0f0c29"): Color de fondo azul noche/púrpura del lienzo.
# - fig.text(0.5, 0.96, ...): Título ejecutivo centrado en la franja superior.

plt.style.use("dark_background")

fig = plt.figure(figsize=(16, 9), dpi=150)
fig.patch.set_facecolor("#0f0c29")

fig.text(
    0.5, 0.96,
    "AUDITORÍA DE STREAMING GLOBAL 360° — DASHBOARD EJECUTIVO EN PYTHON",
    ha="center", va="center", fontsize=16, fontweight="bold", color="white"
)

# --- Sección 2.2: Cinta dinámica de KPIs con caja resaltada (bbox) ---
# - kpi_texto: Cadena formateada que resume dinámicamente sesiones, volumen total,
#   países activos, hora pico y el dispositivo líder con su porcentaje.
# - bbox=dict(...): Dibuja un contenedor redondeado con fondo #16123f y borde dorado #ffbe0b.

kpi_texto = (
    f"Sesiones Analizadas: {total_sesiones:,}  |  "
    f"Volumen Total: {volumen_total_m:.2f}M Horas  |  "
    f"Mercados: {total_paises} Países  |  "
    f"Prime Time: 20:00 hrs  |  "
    f"Pantalla Líder: {disp_horas.index[0]} ({disp_pct.iloc[0]:.1f}%)"
)
fig.text(
    0.5, 0.922, kpi_texto,
    ha="center", va="center", fontsize=10.5, fontweight="bold", color="#ffbe0b",
    bbox=dict(boxstyle="round,pad=0.35", facecolor="#16123f", edgecolor="#ffbe0b", linewidth=1.3)
)

# --- Sección 2.3: Rejilla asimétrica 2x2 y asignación de los 4 subgráficos ---
# - add_gridspec(2, 2): Divide el área útil dejando margen arriba para los KPIs (top=0.85)
#   y abajo para los pies de página (bottom=0.08), con espaciado hspace=0.32 y wspace=0.22.
# - ax1..ax4: Ejes individuales para cada panel del dashboard.

gs = fig.add_gridspec(
    2, 2,
    width_ratios=[1.25, 1.1],
    height_ratios=[1.2, 1.1],
    top=0.85, bottom=0.08, left=0.08, right=0.96, hspace=0.32, wspace=0.22
)

ax1 = fig.add_subplot(gs[0, 0])  # Arriba Izquierda: Heatmap Semanal
ax2 = fig.add_subplot(gs[0, 1])  # Arriba Derecha: Evolución Horaria
ax3 = fig.add_subplot(gs[1, 0])  # Abajo Izquierda: Dispositivos
ax4 = fig.add_subplot(gs[1, 1])  # Abajo Derecha: Top 10 Países


# ==============================================================================
# BLOQUE 3: PANEL 1 (ARRIBA IZQ) - MAPA DE CALOR SEMANAL
# ==============================================================================

# --- Sección 3.1: Renderizado de matriz con separadores de miles ---
# - annot=True y fmt=",d": Muestra enteros con coma de miles (ej. 2,800 y 3,400).
# - cmap="Purples": Escala monocromática púrpura según volumen de horas.
# - linewidths=2.5 y linecolor="#0f0c29": Bordes tipo mosaico entre celdas.

sns.heatmap(
    df_matriz,
    annot=True,
    fmt=",d",
    cmap="Purples",
    linewidths=2.5,
    linecolor="#0f0c29",
    annot_kws={"size": 11, "weight": "bold"},
    cbar_kws={"label": "Miles de Horas"},
    ax=ax1
)

# --- Sección 3.2: Marcos geométricos de enfoque en celdas críticas ---
# - destacados: Lista de tuplas (columna_x, fila_y, color_borde) que señalan los picos:
#   * (4, 0): Viernes Acción (2,800) en amarillo dorado (#ffbe0b).
#   * (5, 0): Sábado Acción (3,400) en rosa neón (#ff006e).
#   * (6, 1): Domingo Ciencia Ficción (3,100) en azul eléctrico (#3a86ff).

destacados = [(4, 0, "#ffbe0b"), (5, 0, "#ff006e"), (6, 1, "#3a86ff")]
for col_x, row_y, color in destacados:
    ax1.add_patch(patches.Rectangle((col_x, row_y), 1, 1, fill=False, edgecolor=color, lw=3.5))

# --- Sección 3.3: Título y formato de etiquetas en ax1 ---
ax1.set_title("1. Mapa de Calor Semanal (Miles de Horas)", fontsize=13, fontweight="bold", pad=12, color="#e0aaff")
ax1.set_xlabel("")
ax1.set_ylabel("")
ax1.tick_params(axis="x", labelsize=10, rotation=20)
ax1.tick_params(axis="y", labelsize=10, rotation=0)


# ==============================================================================
# BLOQUE 4: PANEL 2 (ARRIBA DER) - EVOLUCIÓN HORARIA Y PICO 8:00 PM
# ==============================================================================

# --- Sección 4.1: Filtrado de géneros top y agregación por hora ---
# - df_top: Filtra los 3 géneros principales mediante .isin().
# - hourly: Agrupa por hora y género, suma horas vistas y convierte a millones ('Horas_M').

df_top = df_detalle[df_detalle["Genero"].isin(["Acción", "Ciencia Ficción", "Documentales"])]
hourly = (
    df_top.groupby(["Hora_Inicio", "Genero"])["Horas_Vistas"]
    .sum()
    .reset_index()
)
hourly["Horas_M"] = hourly["Horas_Vistas"] / 1e6

# --- Sección 4.2: Curvas comparativas, marcador 8:00 PM y estética de ax2 ---
# - paleta: Colores diferenciados por género.
# - ax2.axvline("20:00"): Línea vertical punteada amarilla en las 8:00 PM.
# - ax2.text(): Etiqueta "PICO 8:00 PM" al 90% de altura máxima del eje Y.

paleta = {"Acción": "#9d4edd", "Ciencia Ficción": "#3a86ff", "Documentales": "#adb5bd"}
sns.lineplot(
    data=hourly,
    x="Hora_Inicio",
    y="Horas_M",
    hue="Genero",
    palette=paleta,
    marker="o",
    linewidth=3,
    markersize=7,
    ax=ax2
)

ax2.axvline("20:00", color="#ffbe0b", linestyle="--", linewidth=2, alpha=0.85)
ax2.text("20:00", hourly["Horas_M"].max() * 0.90, "  PICO 8:00 PM", color="#ffbe0b", fontweight="bold", fontsize=10)

ax2.set_facecolor("#16123f")
ax2.set_title(f"2. Evolución Horaria (Base: {total_sesiones:,} Sesiones)", fontsize=13, fontweight="bold", pad=12, color="#e0aaff")
ax2.set_xlabel("Hora de Inicio", fontsize=10, fontweight="bold")
ax2.set_ylabel("Horas Vistas (Millones)", fontsize=10, fontweight="bold")
ax2.grid(True, linestyle=":", alpha=0.25)
ax2.legend(title="Género", frameon=True, facecolor="#0f0c29", edgecolor="#7b2cbf", fontsize=9)


# ==============================================================================
# BLOQUE 5: PANEL 3 (ABAJO IZQ) - CONSUMO POR DISPOSITIVO (MILLONES Y %)
# ==============================================================================

# --- Sección 5.1: Barras verticales con destaque del dispositivo líder ---
# - colores_disp: Pinta en amarillo dorado (#ffbe0b) la primera barra (Smart TV) y en púrpura el resto.
# - bars_disp: Colección de rectángulos verticales retornada por ax3.bar().
# - offset_disp: Separación vertical (3% del máximo) entre el borde superior de la barra y el texto.

colores_disp = ["#ffbe0b" if i == 0 else "#7b2cbf" for i in range(len(disp_horas))]
bars_disp = ax3.bar(disp_horas.index, disp_horas.values, color=colores_disp, edgecolor="#e0aaff", linewidth=1.2)
offset_disp = disp_horas.max() * 0.03

# --- Sección 5.2: Etiquetas de doble línea (Millones + Porcentaje) ---
# - zip(bars_disp, disp_pct): Empareja cada barra con su porcentaje calculado en Sección 1.3.
# - textos_disp: Lista con los objetos Text ('30.28M\n(53.6%)', etc.) para animarlos al cierre.

textos_disp = []
for bar, pct in zip(bars_disp, disp_pct):
    t = ax3.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + offset_disp,
        f"{bar.get_height():.2f}M\n({pct:.1f}%)",
        ha="center",
        va="bottom",
        fontsize=9,
        fontweight="bold",
        color="white"
    )
    textos_disp.append(t)

# --- Sección 5.3: Escala vertical (25% de margen superior) y estilo de ax3 ---
ax3.set_facecolor("#16123f")
ax3.set_ylim(0, disp_horas.max() * 1.25)
ax3.set_title(f"3. Consumo por Dispositivo (Líder: {disp_horas.index[0]})", fontsize=13, fontweight="bold", pad=10, color="#e0aaff")
ax3.set_ylabel("Horas Vistas (Millones)", fontsize=10, fontweight="bold")
ax3.grid(True, axis="y", linestyle=":", alpha=0.25)


# ==============================================================================
# BLOQUE 6: PANEL 4 (ABAJO DER) - TOP 10 AUDIENCIA GLOBAL Y PIES DE PÁGINA
# ==============================================================================

# --- Sección 6.1: Ordenamiento horizontal y jerarquía cromática de podio ---
# - pais_ord: Ordena ascendentemente para que el país #1 quede en la fila superior en barh().
# - colores_pais: Asigna colores de podio:
#   * #1 Mundial (último índice): Rosa neón (#ff006e).
#   * Top 2 y Top 3 (penúltimo y antepenúltimo): Amarillo dorado (#ffbe0b).
#   * Puestos 4 al 10: Azul eléctrico (#3a86ff).

pais_ord = pais_resumen.sort_values(by="Horas_M", ascending=True)
colores_pais = [
    "#ff006e" if i == len(pais_ord) - 1 else ("#ffbe0b" if i >= len(pais_ord) - 3 else "#3a86ff")
    for i in range(len(pais_ord))
]
bars_pais = ax4.barh(pais_ord["Etiqueta"], pais_ord["Horas_M"], color=colores_pais, edgecolor="#e0aaff", linewidth=1.1)
offset_pais = pais_ord["Horas_M"].max() * 0.02

# --- Sección 6.2: Etiquetas de valor en millones a la derecha de cada barra ---
textos_pais = []
for bar in bars_pais:
    t = ax4.text(
        bar.get_width() + offset_pais,
        bar.get_y() + bar.get_height() / 2,
        f"{bar.get_width():.2f}M",
        ha="left",
        va="center",
        fontsize=9.5,
        fontweight="bold",
        color="white"
    )
    textos_pais.append(t)

# --- Sección 6.3: Límites del eje X, título dinámico y pies de página ---
# - lider_pais: Extrae el nombre del país #1 (fila 0 de pais_resumen).
# - fig.text(0.02, 0.02) y fig.text(0.98, 0.02): Créditos inferiores de fuente y autoría.

ax4.set_facecolor("#16123f")
ax4.set_xlim(0, pais_ord["Horas_M"].max() * 1.18)
lider_pais = pais_resumen.iloc[0]["Pais"]
ax4.set_title(f"4. Top 10 Audiencia Global (Líder: {lider_pais})", fontsize=13, fontweight="bold", pad=10, color="#e0aaff")
ax4.set_xlabel("Horas Vistas (Millones)", fontsize=10, fontweight="bold")
ax4.tick_params(axis="y", labelsize=9.5)
ax4.grid(True, axis="x", linestyle=":", alpha=0.25)

fig.text(0.02, 0.02, f"Fuente: {archivo} ({total_sesiones:,} sesiones)", fontsize=9, color="#9ca3af", style="italic")
fig.text(0.98, 0.02, "Ing. Juancito Peña · Auditoría de Streaming Global 360°", ha="right", fontsize=9.5, fontweight="bold", color="#c77dff")


# ==============================================================================
# BLOQUE 7: MOTOR DE ANIMACIÓN PROGRESIVA Y EXPORTACIÓN GIF
# ==============================================================================

# --- Sección 7.1: Captura de artistas gráficos y estados finales ---
# Se almacenan las referencias de los elementos dibujados y sus valores objetivo (100%)
# para interpolarlos en cada fotograma sin redibujar los ejes:
# - textos_heatmap, recuadros: Números de celdas y 3 marcos de resaltado de ax1.
# - lineas, linea_pico, texto_pico: Series horarias y alerta de las 20:00 en ax2.
# - alturas_disp, anchos_pais: Dimensiones finales de las barras en ax3 y ax4.
# - total_puntos y total_pasos: Duración base + 8 frames extra para el cierre visual.

textos_heatmap = ax1.texts
recuadros = ax1.patches
lineas = ax2.lines[:3]
linea_pico = ax2.lines[3]
texto_pico = ax2.texts[0]

datos_lineas = [(l.get_xdata(), l.get_ydata()) for l in lineas]
alturas_disp = [b.get_height() for b in bars_disp]
anchos_pais = [b.get_width() for b in bars_pais]

total_puntos = len(datos_lineas[0][0])
total_pasos = total_puntos + 8

# --- Sección 7.2: Función callback animar(frame) ejecutada en cada fotograma ---
def animar(frame):
    # Factor normalizado de avance [0.0 -> 1.0] durante la fase principal
    progreso = min(frame + 1, total_puntos) / total_puntos

    # 1. Revelado progresivo de números dentro del Heatmap
    visibles_hm = int(progreso * len(textos_heatmap))
    for i, txt in enumerate(textos_heatmap):
        txt.set_visible(i < visibles_hm)

    # 2. Dibujo progresivo de curvas horarias y disparo de la alerta 8:00 PM
    paso_linea = min(frame + 1, total_puntos)
    for line, (xdata, ydata) in zip(lineas, datos_lineas):
        line.set_data(xdata[:paso_linea], ydata[:paso_linea])

    mostrar_pico = "20:00" in list(datos_lineas[0][0][:paso_linea])
    linea_pico.set_visible(mostrar_pico)
    texto_pico.set_visible(mostrar_pico)

    # 3. Escalado vertical de barras de Dispositivos y revelado de cifras + % al 98%
    for bar, h_final, txt in zip(bars_disp, alturas_disp, textos_disp):
        bar.set_height(h_final * progreso)
        txt.set_visible(progreso >= 0.98)

    # 4. Escalado horizontal de barras del Top 10 Países y revelado de cifras al 98%
    for bar, w_final, txt in zip(bars_pais, anchos_pais, textos_pais):
        bar.set_width(w_final * progreso)
        txt.set_visible(progreso >= 0.98)

    # 5. Encendido escalonado (cada 2 frames) de los 3 recuadros destacados al cierre
    for idx, rect in enumerate(recuadros):
        rect.set_visible(frame >= total_puntos + (idx * 2))

# --- Sección 7.3: Ejecución de FuncAnimation y exportación a GIF ---
# - interval=400: 400 ms por fotograma para una animación fluida y legible.
# - ani.save(..., writer="pillow", fps=3): Exporta el archivo GIF animado a 3 FPS.

ani = FuncAnimation(fig, animar, frames=total_pasos, interval=400, repeat=False)
ani.save("dashboard_ejecutivo_streaming_360.gif", writer="pillow", fps=3)
plt.show()
