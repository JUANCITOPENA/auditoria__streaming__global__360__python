# ==============================================================================
# GENERADOR DE CAPTURAS VISUALES DE LAS 3 HOJAS DEL DATASET Y EDA
# Proyecto: Auditoría de Streaming Global 360°
# Autor: Ing. Juancito Peña
# ==============================================================================
import os
import json
import matplotlib
matplotlib.use("Agg")

import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EXCEL_PATH = os.path.join(BASE_DIR, "Auditoria_Streaming_Global_360.xlsx")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
os.makedirs(ASSETS_DIR, exist_ok=True)

BG_DARK = "#0f0c29"
PANEL_BG = "#16123f"
HEADER_BG = "#2b1957"
ROW_ALT = "#1b1647"
ROW_EVEN = "#141038"
TEXT_ACCENT = "#e0aaff"
COLOR_GOLD = "#ffbe0b"
COLOR_PINK = "#ff006e"
COLOR_BLUE = "#3a86ff"
BORDER_COLOR = "#3c2a6e"


def render_tabla_imagen(df_display, titulo, subtitulo, footer_izq, out_path, figsize=(13, 5.5), col_widths=None, highlight_rows=None):
    fig, ax = plt.subplots(figsize=figsize, dpi=180)
    fig.patch.set_facecolor(BG_DARK)
    ax.set_facecolor(BG_DARK)
    ax.axis("off")

    fig.text(0.5, 0.94, titulo, ha="center", va="top", fontsize=14.5, fontweight="bold", color="white")
    fig.text(0.5, 0.875, subtitulo, ha="center", va="top", fontsize=9.8, fontweight="bold", color=TEXT_ACCENT)

    table = ax.table(
        cellText=df_display.values,
        colLabels=df_display.columns,
        loc="center",
        cellLoc="center",
        colWidths=col_widths,
        bbox=[0.01, 0.06, 0.98, 0.76],
    )
    table.auto_set_font_size(False)
    table.set_fontsize(9.2)

    n_rows, n_cols = df_display.shape
    highlight_rows = highlight_rows or {}

    for (r, c), cell in table.get_celld().items():
        cell.set_edgecolor(BORDER_COLOR)
        cell.set_linewidth(0.9)
        if r == 0:
            cell.set_facecolor(HEADER_BG)
            cell.set_text_props(weight="bold", color=COLOR_GOLD, fontsize=9.5)
        else:
            row_idx = r - 1
            if row_idx in highlight_rows:
                bg, txt_color, is_bold = highlight_rows[row_idx]
                cell.set_facecolor(bg)
                cell.set_text_props(color=txt_color, weight="bold" if is_bold else "normal")
            else:
                cell.set_facecolor(ROW_EVEN if row_idx % 2 == 0 else ROW_ALT)
                cell.set_text_props(color="white", weight="bold" if c == 0 else "normal")

    fig.text(0.015, 0.015, footer_izq, fontsize=8.5, color="#b8b8d1", alpha=0.9)
    fig.text(
        0.985,
        0.015,
        "Ing. Juancito Peña · Auditoría de Streaming Global 360°",
        fontsize=8.5,
        color=TEXT_ACCENT,
        ha="right",
        fontweight="bold",
    )

    fig.savefig(out_path, dpi=180, facecolor=BG_DARK)
    plt.close(fig)


# ------------------------------------------------------------------------------
# HOJA 1: 1_Matriz_Semanal
# ------------------------------------------------------------------------------
df1 = pd.read_excel(EXCEL_PATH, sheet_name="1_Matriz_Semanal", nrows=5)
dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
for d in dias:
    df1[d] = pd.to_numeric(df1[d], errors="coerce").fillna(0).astype(int)
df1["Total Semanal"] = df1[dias].sum(axis=1)

total_row = {"Genero": "TOTAL GLOBAL"}
for d in dias + ["Total Semanal"]:
    total_row[d] = int(df1[d].sum())
df1_show = pd.concat([df1, pd.DataFrame([total_row])], ignore_index=True)

df1_fmt = df1_show.copy()
for d in dias + ["Total Semanal"]:
    df1_fmt[d] = df1_fmt[d].apply(lambda x: f"{x:,}")

render_tabla_imagen(
    df1_fmt,
    titulo="HOJA 1 · 1_Matriz_Semanal — CONSUMO SEMANAL POR GÉNERO (MILES DE HORAS)",
    subtitulo="Estructura: 5 géneros × 7 días de la semana + Total Semanal consolidado | 0 valores faltantes en la matriz activa",
    footer_izq="Archivo: Auditoria_Streaming_Global_360.xlsx · Hoja: 1_Matriz_Semanal",
    out_path=os.path.join(ASSETS_DIR, "dataset_hoja1_matriz_semanal.png"),
    figsize=(13.5, 4.8),
    col_widths=[0.16, 0.095, 0.095, 0.11, 0.095, 0.095, 0.095, 0.105, 0.13],
    highlight_rows={5: ("#24164f", COLOR_GOLD, True)},
)

# ------------------------------------------------------------------------------
# HOJA 2: 2_Streaming_Global (Muestra de 10 sesiones)
# ------------------------------------------------------------------------------
df2 = pd.read_excel(EXCEL_PATH, sheet_name="2_Streaming_Global")
df2_sample = df2.head(10).copy()
df2_sample["Horas_Vistas"] = df2_sample["Horas_Vistas"].apply(lambda x: f"{x:,.2f}")
df2_sample["Retencion_Pct"] = df2_sample["Retencion_Pct"].apply(lambda x: f"{x:.1f}%")

render_tabla_imagen(
    df2_sample,
    titulo="HOJA 2 · 2_Streaming_Global — TABLA TRANSACCIONAL GRANULAR (MUESTRA 10 DE 14,999 SESIONES)",
    subtitulo=f"14,999 registros × 9 variables | 0 nulos | Horas promedio: {df2['Horas_Vistas'].mean():,.2f} | Retención promedio: {df2['Retencion_Pct'].mean():.1f}%",
    footer_izq="Archivo: Auditoria_Streaming_Global_360.xlsx · Hoja: 2_Streaming_Global (Primeras 10 filas)",
    out_path=os.path.join(ASSETS_DIR, "dataset_hoja2_streaming_global.png"),
    figsize=(14.5, 6.2),
    col_widths=[0.10, 0.10, 0.09, 0.14, 0.11, 0.10, 0.13, 0.12, 0.09],
)

# ------------------------------------------------------------------------------
# HOJA 3: 3_Resumen_Paises (Tabla completa de los 17 países)
# ------------------------------------------------------------------------------
df3 = pd.read_excel(EXCEL_PATH, sheet_name="3_Resumen_Paises")
df3_fmt = df3.copy()
df3_fmt.insert(0, "#", range(1, len(df3_fmt) + 1))
df3_fmt["Total_Sesiones"] = df3_fmt["Total_Sesiones"].apply(lambda x: f"{x:,}")
df3_fmt["Horas_Vistas_Totales"] = df3_fmt["Horas_Vistas_Totales"].apply(lambda x: f"{x:,.2f}")
df3_fmt["Horas_Vistas_Miles"] = df3_fmt["Horas_Vistas_Miles"].apply(lambda x: f"{x:,.1f}k")
df3_fmt["Retencion_Promedio_Pct"] = df3_fmt["Retencion_Promedio_Pct"].apply(lambda x: f"{x:.1f}%")

render_tabla_imagen(
    df3_fmt,
    titulo="HOJA 3 · 3_Resumen_Paises — CONSOLIDADO EJECUTIVO GLOBAL (17 MERCADOS)",
    subtitulo="17 países × 6 métricas | 0 nulos | Podio destacado: #1 Estados Unidos (Rosa Neón) · #2 Brasil y #3 Reino Unido (Dorado)",
    footer_izq="Archivo: Auditoria_Streaming_Global_360.xlsx · Hoja: 3_Resumen_Paises (Tabla completa)",
    out_path=os.path.join(ASSETS_DIR, "dataset_hoja3_resumen_paises.png"),
    figsize=(14.0, 8.2),
    col_widths=[0.05, 0.18, 0.19, 0.13, 0.18, 0.14, 0.13],
    highlight_rows={
        0: ("#3b0d38", COLOR_PINK, True),
        1: ("#332812", COLOR_GOLD, True),
        2: ("#332812", COLOR_GOLD, True),
    },
)

# ------------------------------------------------------------------------------
# RESUMEN EDA PARA DOCUMENTACIÓN EXACTA EN README
# ------------------------------------------------------------------------------
eda = {
    "hoja1_total_miles": int(total_row["Total Semanal"]),
    "hoja2_filas": int(len(df2)),
    "hoja2_cols": int(df2.shape[1]),
    "hoja2_nulos": int(df2.isna().sum().sum()),
    "horas_min": round(float(df2["Horas_Vistas"].min()), 2),
    "horas_mean": round(float(df2["Horas_Vistas"].mean()), 2),
    "horas_median": round(float(df2["Horas_Vistas"].median()), 2),
    "horas_max": round(float(df2["Horas_Vistas"].max()), 2),
    "retencion_min": round(float(df2["Retencion_Pct"].min()), 1),
    "retencion_mean": round(float(df2["Retencion_Pct"].mean()), 1),
    "retencion_median": round(float(df2["Retencion_Pct"].median()), 1),
    "retencion_max": round(float(df2["Retencion_Pct"].max()), 1),
    "hoja3_paises": int(len(df3)),
    "hoja3_nulos": int(df3.isna().sum().sum()),
    "hoja3_retencion_min": round(float(df3["Retencion_Promedio_Pct"].min()), 1),
    "hoja3_retencion_max": round(float(df3["Retencion_Promedio_Pct"].max()), 1),
}
print(json.dumps(eda, indent=2, ensure_ascii=False))
