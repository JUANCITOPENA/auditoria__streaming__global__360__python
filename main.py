# ==============================================================================
# BLOQUE 0: IMPORTACIÓN DE LIBRERÍAS Y DEPENDENCIAS DEL PROYECTO
# ==============================================================================
# Propósito: Cargar el ecosistema de análisis de datos, visualización estadística
# y renderizado animado en memoria.
# - pandas (pd): Motor tabular para leer Excel, limpiar datos, filtrar y agrupar.
# - numpy (np): Soporte matemático y manejo de arreglos numéricos vectorizados.
# - seaborn (sns): Visualización estadística de alto nivel (Heatmap y Lineplot).
# - matplotlib.pyplot (plt): Control del lienzo 16:9, cuadrícula GridSpec y ejes.
# - matplotlib.patches (patches): Primitivas vectoriales para los recuadros de enfoque.
# - FuncAnimation: Controlador fotograma a fotograma exportable a GIF vía Pillow.
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation


# ==============================================================================
# BLOQUE 1: INGESTA, LIMPIEZA Y TRANSFORMACIÓN DE DATOS GLOBALES
# ==============================================================================

# --- Sección 1.1: Carga de hojas desde Excel y saneamiento numérico ---
# - archivo: Ruta exacta del libro Excel que contiene las dos fuentes de datos.
# - df_matriz: Lee las primeras 5 filas (nrows=5) de la hoja "1_Matriz_Semanal",
#   fijando "Genero" como índice (index_col) para cruzar filas vs. días de semana.
# - apply(pd.to_numeric, errors="coerce").fillna(0).astype(int): Convierte celdas
#   a números forzando errores a NaN, rellena vacíos con 0 y castea a entero puro
#   (indispensable para que el formato ',d' del mapa de calor no falle).
# - df_detalle: Carga la base granular de 15,000 sesiones ("2_Streaming_Global").
archivo = "Auditoria_Streaming_Global_360.xlsx"

df_matriz = pd.read_excel(archivo, sheet_name="1_Matriz_Semanal", nrows=5, index_col="Genero")
df_matriz = df_matriz.apply(pd.to_numeric, errors="coerce").fillna(0).astype(int)

df_detalle = pd.read_excel(archivo, sheet_name="2_Streaming_Global")

# --- Sección 1.2: Ranking de Dispositivos y Top 10 Países (en Millones de Horas) ---
# - disp_horas: Agrupa por 'Dispositivo', suma 'Horas_Vistas', divide entre 1e6
#   (1,000,000) para escalar a millones y ordena descendentemente (líder en índice 0).
# - pais_resumen: Agrupa por 'Pais' y 'Region' conservando ambas como columnas
#   (as_index=False), ordena de mayor a menor consumo y extrae el Top 10 (.head(10)).
# - pais_resumen["Horas_M"]: Nueva columna métrica expresada en millones de horas.
disp_horas = (df_detalle.groupby("Dispositivo")["Horas_Vistas"].sum() / 1e6).sort_values(ascending=False)

pais_resumen = (
    df_detalle.groupby(["Pais", "Region"], as_index=False)["Horas_Vistas"]
    .sum()
    .sort_values(by="Horas_Vistas", ascending=False)
    .head(10)
)
pais_resumen["Horas_M"] = pais_resumen["Horas_Vistas"] / 1e6

# --- Sección 1.3: Enriquecimiento de etiquetas con abreviatura regional ---
# - map_reg: Diccionario de traducción que compacta nombres largos de regiones
#   a siglas internacionales limpias (ej. "Norteamérica" -> "NA", "Europa" -> "EU").
# - pais_resumen["Etiqueta"]: Recorre cada fila (axis=1) con apply() y concatena
#   el país con su sigla regional usando .get() como respaldo seguro.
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
# BLOQUE 2: CONFIGURACIÓN DEL LIENZO PANORÁMICO 16:9 (CUADRÍCULA 2x2)
# ==============================================================================

# --- Sección 2.1: Estilo oscuro global y dimensiones cinematográficas 16:9 ---
# - plt.style.use("dark_background"): Establece ejes y textos claros sobre fondo oscuro.
# - fig: Lienzo principal de 16x9 pulgadas a 150 DPI (2400x1350 píxeles reales).
# - fig.patch.set_facecolor("#0f0c29"): Aplica el tono azul noche/púrpura base.
plt.style.use("dark_background")

fig = plt.figure(figsize=(16, 9), dpi=150)
fig.patch.set_facecolor("#0f0c29")

# --- Sección 2.2: Rejilla asimétrica GridSpec y creación de los 4 subgráficos ---
# - add_gridspec(2, 2): Divide la pantalla en 2 filas x 2 columnas:
#   * width_ratios=[1.25, 1.1]: Da más ancho a la columna izquierda (Heatmap).
#   * height_ratios=[1.2, 1.1]: Da mayor altura a la fila superior.
# - ax1, ax2, ax3, ax4: Objetos Axes individuales para cada panel del dashboard.
gs = fig.add_gridspec(2, 2, width_ratios=[1.25, 1.1], height_ratios=[1.2, 1.1])

ax1 = fig.add_subplot(gs[0, 0])  # Arriba Izquierda: Heatmap Semanal
ax2 = fig.add_subplot(gs[0, 1])  # Arriba Derecha: Pico Horario 8 PM
ax3 = fig.add_subplot(gs[1, 0])  # Abajo Izquierda: Dispositivos
ax4 = fig.add_subplot(gs[1, 1])  # Abajo Derecha: Top 10 Países Global


# ==============================================================================
# BLOQUE 3: PANEL 1 (ARRIBA IZQ) - MAPA DE CALOR SEMANAL (HEATMAP PURPLES)
# ==============================================================================

# --- Sección 3.1: Renderizado de la matriz con separadores de miles ---
# - annot=True y fmt=",d": Dibuja el valor numérico con coma de miles en cada celda.
# - cmap="Purples": Mapa de color gradual violeta (más oscuro = mayor consumo).
# - linewidths=2.5 y linecolor="#0f0c29": Separa cada celda como un mosaico limpio.
# - cbar_kws: Configura la etiqueta de la barra de referencia lateral.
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

# --- Sección 3.2: Resaltado geométrico de celdas estratégicas ---
# - destacados: Lista de tuplas (columna_x, fila_y, color_hex) con coordenadas 0-index:
#   * (4, 0): Viernes · Acción (2,800) resaltado en amarillo dorado (#ffbe0b).
#   * (5, 0): Sábado · Acción (3,400) resaltado en rosa neón (#ff006e).
#   * (6, 1): Domingo · Ciencia Ficción (3,100) resaltado en azul eléctrico (#3a86ff).
# - patches.Rectangle(): Dibuja un marco hueco (fill=False, lw=3.5) sobre cada celda.
destacados = [(4, 0, "#ffbe0b"), (5, 0, "#ff006e"), (6, 1, "#3a86ff")]
for col_x, row_y, color in destacados:
    ax1.add_patch(patches.Rectangle((col_x, row_y), 1, 1, fill=False, edgecolor=color, lw=3.5))

# --- Sección 3.3: Título y rotación de etiquetas en ax1 ---
ax1.set_title("1. Mapa de Calor Semanal (Miles de Horas)", fontsize=13, fontweight="bold", pad=12, color="#e0aaff")
ax1.set_xlabel("")
ax1.set_ylabel("")
ax1.tick_params(axis="x", labelsize=10, rotation=20)
ax1.tick_params(axis="y", labelsize=10, rotation=0)


# ==============================================================================
# BLOQUE 4: PANEL 2 (ARRIBA DER) - PICO HORARIO GLOBAL 8:00 PM
# ==============================================================================

# --- Sección 4.1: Filtrado de géneros top y agregación por franja horaria ---
# - df_top: Filtra los 3 géneros de estudio usando .isin().
# - hourly: Agrupa por 'Hora_Inicio' y 'Genero', suma horas y escala a millones ('Horas_M').
df_top = df_detalle[df_detalle["Genero"].isin(["Acción", "Ciencia Ficción", "Documentales"])]
hourly = (
    df_top.groupby(["Hora_Inicio", "Genero"])["Horas_Vistas"]
    .sum()
    .reset_index()
)
hourly["Horas_M"] = hourly["Horas_Vistas"] / 1e6

# --- Sección 4.2: Curvas de evolución horaria y marcador Prime Time ---
# - paleta: Diccionario de colores fijos por género para coherencia visual.
# - sns.lineplot(): Traza las líneas con marcadores circulares (marker="o", markersize=7).
# - ax2.axvline("20:00"): Línea vertical discontinua dorada señalando las 8:00 PM.
# - ax2.text(): Etiqueta "PICO GLOBAL 8:00 PM" al 90% de altura máxima del eje Y.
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
ax2.text("20:00", hourly["Horas_M"].max() * 0.90, "  PICO GLOBAL 8:00 PM", color="#ffbe0b", fontweight="bold", fontsize=10)

# --- Sección 4.3: Estética interna, cuadrícula y leyenda de ax2 ---
# - len(df_detalle):, en el título: Calcula dinámicamente el total de sesiones (15,000).
ax2.set_facecolor("#16123f")
ax2.set_title(f"2. Consumo por Hora (Base: {len(df_detalle):,} Sesiones)", fontsize=13, fontweight="bold", pad=12, color="#e0aaff")
ax2.set_xlabel("Hora de Inicio", fontsize=10, fontweight="bold")
ax2.set_ylabel("Horas Vistas (Millones)", fontsize=10, fontweight="bold")
ax2.grid(True, linestyle=":", alpha=0.25)
ax2.legend(title="Género", frameon=True, facecolor="#0f0c29", edgecolor="#7b2cbf", fontsize=9)


# ==============================================================================
# BLOQUE 5: PANEL 3 (ABAJO IZQ) - CONSUMO POR DISPOSITIVO
# ==============================================================================

# --- Sección 5.1: Construcción de barras verticales y destaque del líder ---
# - colores_disp: Comprensión de lista que pinta en amarillo dorado (#ffbe0b) la barra
#   en índice 0 (dispositivo líder) y en púrpura (#7b2cbf) el resto de pantallas.
# - bars_disp: Objeto BarContainer con los 5 rectángulos verticales de cada dispositivo.
# - offset_disp: Desplazamiento vertical (3% del máximo) para separar el número de la barra.
colores_disp = ["#ffbe0b" if i == 0 else "#7b2cbf" for i in range(len(disp_horas))]
bars_disp = ax3.bar(disp_horas.index, disp_horas.values, color=colores_disp, edgecolor="#e0aaff", linewidth=1.2)
offset_disp = disp_horas.max() * 0.03

# --- Sección 5.2: Generación de etiquetas numéricas sobre cada barra ---
# - textos_disp: Lista que guarda cada objeto Text ('2.48M', '1.43M', etc.) ubicado
#   en el centro horizontal de la barra (get_x() + get_width()/2) para poder
#   ocultarlo y revelarlo sincronizadamente durante la animación.
textos_disp = []
for bar in bars_disp:
    t = ax3.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + offset_disp,
        f"{bar.get_height():.2f}M",
        ha="center",
        va="bottom",
        fontsize=10,
        fontweight="bold",
        color="white"
    )
    textos_disp.append(t)

# --- Sección 5.3: Ajuste de escala Y y título dinámico del panel 3 ---
# - set_ylim(0, max * 1.20): Deja un 20% de aire superior para que las cifras no toquen el borde.
# - disp_horas.index[0]: Extrae automáticamente el nombre del dispositivo ganador ('Smart TV').
ax3.set_facecolor("#16123f")
ax3.set_ylim(0, disp_horas.max() * 1.20)
ax3.set_title(f"3. Consumo por Dispositivo (Líder: {disp_horas.index[0]})", fontsize=13, fontweight="bold", pad=10, color="#e0aaff")
ax3.set_ylabel("Horas Vistas (Millones)", fontsize=10, fontweight="bold")
ax3.grid(True, axis="y", linestyle=":", alpha=0.25)


# ==============================================================================
# BLOQUE 6: PANEL 4 (ABAJO DER) - TOP 10 PAÍSES GLOBALES (PODIO DE COLOR)
# ==============================================================================

# --- Sección 6.1: Ordenamiento horizontal y paleta jerárquica tipo podio ---
# - pais_ord: Ordena pais_resumen de menor a mayor (ascending=True) porque Matplotlib
#   dibuja barh() de abajo hacia arriba; así el país #1 queda en la fila superior.
# - colores_pais: Asigna colores según posición en el ranking:
#   * Puesto #1 (último índice, len - 1): Rosa neón vibrante (#ff006e).
#   * Puestos #2 y #3 (índices >= len - 3): Amarillo dorado (#ffbe0b).
#   * Puestos #4 al #10: Azul eléctrico (#3a86ff).
# - bars_pais y offset_pais: Barras horizontales y margen derecho del 2% para las cifras.
pais_ord = pais_resumen.sort_values(by="Horas_M", ascending=True)
colores_pais = [
    "#ff006e" if i == len(pais_ord) - 1 else ("#ffbe0b" if i >= len(pais_ord) - 3 else "#3a86ff")
    for i in range(len(pais_ord))
]
bars_pais = ax4.barh(pais_ord["Etiqueta"], pais_ord["Horas_M"], color=colores_pais, edgecolor="#e0aaff", linewidth=1.1)
offset_pais = pais_ord["Horas_M"].max() * 0.02

# --- Sección 6.2: Etiquetas de valor a la derecha de cada barra horizontal ---
# - textos_pais: Lista de objetos Text alineados a la izquierda (ha="left") y centrados
#   verticalmente (va="center") respecto al grosor de cada barra horizontal.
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

# --- Sección 6.3: Límites del eje X, título dinámico y encabezado maestro ---
# - set_xlim(0, max * 1.18): Añade 18% de espacio a la derecha para los textos en millones.
# - lider_pais: Obtiene el país #1 desde la primera fila de pais_resumen.
# - plt.suptitle(): Título principal centrado de toda la lámina 16:9 (y=0.98).
# - plt.tight_layout(rect=[0, 0, 1, 0.95]): Ajusta márgenes internos respetando el 5% superior.
ax4.set_facecolor("#16123f")
ax4.set_xlim(0, pais_ord["Horas_M"].max() * 1.18)
lider_pais = pais_resumen.iloc[0]["Pais"]
ax4.set_title(f"4. Top 10 Audiencia Global (Líder: {lider_pais})", fontsize=13, fontweight="bold", pad=10, color="#e0aaff")
ax4.set_xlabel("Horas Vistas (Millones)", fontsize=10, fontweight="bold")
ax4.tick_params(axis="y", labelsize=9.5)
ax4.grid(True, axis="x", linestyle=":", alpha=0.25)

plt.suptitle("AUDITORÍA DE STREAMING GLOBAL 360°: GÉNEROS, HORARIOS, DISPOSITIVOS Y TOP 10 PAÍSES", fontsize=16, fontweight="bold", color="white", y=0.98)
plt.tight_layout(rect=[0, 0, 1, 0.95])


# ==============================================================================
# BLOQUE 7: MOTOR DE ANIMACIÓN PROGRESIVA EN LOS 4 PANELES Y EXPORTACIÓN GIF
# ==============================================================================

# --- Sección 7.1: Extracción de artistas gráficos ya renderizados en los 4 ejes ---
# En lugar de borrar y redibujar los gráficos en cada fotograma (lo cual sería lento),
# capturamos las referencias a los objetos gráficos existentes para modificarlos en vivo:
# - textos_heatmap: Lista con los 35 números anotados dentro de las celdas de ax1.
# - recuadros: Lista con los 3 rectángulos de resaltado añadidos a ax1.
# - lineas: Primeras 3 líneas de ax2 (Acción, Ciencia Ficción y Documentales).
# - linea_pico: Cuarta línea de ax2 (la línea vertical punteada de las 20:00).
# - texto_pico: Etiqueta de texto "PICO GLOBAL 8:00 PM" de ax2.
textos_heatmap = ax1.texts
recuadros = ax1.patches
lineas = ax2.lines[:3]
linea_pico = ax2.lines[3]
texto_pico = ax2.texts[0]

# --- Sección 7.2: Respaldo de coordenadas objetivo y cálculo de fotogramas ---
# - datos_lineas: Guarda las tuplas (array_X, array_Y) completas de cada curva.
# - alturas_disp: Guarda la altura final (100%) de cada barra vertical de dispositivos.
# - anchos_pais: Guarda el ancho final (100%) de cada barra horizontal de países.
# - total_puntos: Cantidad de horas en el eje X (duración de la fase de crecimiento).
# - total_pasos: Duración total de la animación (total_puntos + 8 frames extra al final
#   para encender los recuadros de enfoque y sostener el dashboard completo en pantalla).
datos_lineas = [(l.get_xdata(), l.get_ydata()) for l in lineas]
alturas_disp = [b.get_height() for b in bars_disp]
anchos_pais = [b.get_width() for b in bars_pais]

total_puntos = len(datos_lineas[0][0])
total_pasos = total_puntos + 8

# --- Sección 7.3: Función callback animar(frame) ejecutada en cada fotograma ---
def animar(frame):
    # Calcula el porcentaje de avance normalizado [0.0 -> 1.0] durante los pasos activos.
    # Al llegar a total_puntos, progreso se mantiene fijo en 1.0 (100%).
    progreso = min(frame + 1, total_puntos) / total_puntos

    # PASO 1 (Panel 1 - Heatmap): Calcula cuántos números deben ser visibles según el
    # progreso actual y enciende secuencialmente su propiedad .set_visible(True/False).
    visibles_hm = int(progreso * len(textos_heatmap))
    for i, txt in enumerate(textos_heatmap):
        txt.set_visible(i < visibles_hm)

    # PASO 2 (Panel 2 - Líneas y Alerta 8 PM): Recorta los vectores X e Y hasta el índice
    # paso_linea mediante .set_data(), haciendo que las 3 curvas avancen de izquierda a derecha.
    # Cuando el recorrido alcanza la marca "20:00", enciende la línea punteada y el texto pico.
    paso_linea = min(frame + 1, total_puntos)
    for line, (xdata, ydata) in zip(lineas, datos_lineas):
        line.set_data(xdata[:paso_linea], ydata[:paso_linea])

    mostrar_pico = "20:00" in list(datos_lineas[0][0][:paso_linea])
    linea_pico.set_visible(mostrar_pico)
    texto_pico.set_visible(mostrar_pico)

    # PASO 3 (Panel 3 - Barras Dispositivos): Multiplica la altura final de cada barra por
    # el factor 'progreso' para simular crecimiento vertical; revela las cifras al 98%.
    for bar, h_final, txt in zip(bars_disp, alturas_disp, textos_disp):
        bar.set_height(h_final * progreso)
        txt.set_visible(progreso >= 0.98)

    # PASO 4 (Panel 4 - Barras Top 10 Países): Multiplica el ancho final de cada barra por
    # 'progreso' para simular crecimiento horizontal; revela las cifras al llegar al 98%.
    for bar, w_final, txt in zip(bars_pais, anchos_pais, textos_pais):
        bar.set_width(w_final * progreso)
        txt.set_visible(progreso >= 0.98)

    # PASO 5 (Cierre Dramático - Recuadros Heatmap): Una vez completadas todas las gráficas
    # (frame >= total_puntos), enciende uno por uno cada 2 fotogramas los 3 marcos destacados.
    for idx, rect in enumerate(recuadros):
        rect.set_visible(frame >= total_puntos + (idx * 2))

# --- Sección 7.4: Compilación de la animación, exportación a GIF y renderizado ---
# - FuncAnimation(): Orquesta la llamada a animar() a lo largo de total_pasos frames.
#   * interval=400: Retardo de 400 milisegundos entre fotogramas en vista previa.
#   * repeat=False: Evita reinicios automáticos al finalizar la secuencia.
# - ani.save(): Exporta el dashboard animado a archivo GIF usando Pillow a 3 FPS.
# - plt.show(): Despliega la ventana final interactiva en pantalla.
ani = FuncAnimation(fig, animar, frames=total_pasos, interval=400, repeat=False)
ani.save("dashboard_streaming_global_16_9.gif", writer="pillow", fps=3)
plt.show()
