# ==============================================================================
# GENERADOR DE VISUALES INDIVIDUALES Y PORTADA EJECUTIVA (360°)
# Proyecto: Auditoría de Streaming Global 360°
# Autor: Ing. Juancito Peña
# ==============================================================================
import os
import json
import matplotlib
matplotlib.use("Agg")  # Renderizado headless de alta resolución sin ventanas GUI

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# ------------------------------------------------------------------------------
# CONFIGURACIÓN GLOBAL Y RUTAS
# ------------------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EXCEL_PATH = os.path.join(BASE_DIR, "Auditoria_Streaming_Global_360.xlsx")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
os.makedirs(ASSETS_DIR, exist_ok=True)

BG_DARK = "#0f0c29"
PANEL_BG = "#16123f"
TEXT_ACCENT = "#e0aaff"
COLOR_PINK = "#ff006e"
COLOR_GOLD = "#ffbe0b"
COLOR_BLUE = "#3a86ff"
COLOR_PURPLE = "#9d4edd"
COLOR_PURPLE_DEEP = "#7b2cbf"
COLOR_GRAY = "#adb5bd"

plt.style.use("dark_background")

# ------------------------------------------------------------------------------
# CARGA Y TRANSFORMACIÓN DE DATOS
# ------------------------------------------------------------------------------
df_matriz = pd.read_excel(EXCEL_PATH, sheet_name="1_Matriz_Semanal", nrows=5, index_col="Genero")
df_matriz = df_matriz.apply(pd.to_numeric, errors="coerce").fillna(0).astype(int)

df_detalle = pd.read_excel(EXCEL_PATH, sheet_name="2_Streaming_Global")

total_sesiones = len(df_detalle)
total_horas_m = df_detalle["Horas_Vistas"].sum() / 1e6
total_paises = df_detalle["Pais"].nunique()
total_generos = df_detalle["Genero"].nunique()
total_dispositivos = df_detalle["Dispositivo"].nunique()

# Dispositivos
disp_horas = (df_detalle.groupby("Dispositivo")["Horas_Vistas"].sum() / 1e6).sort_values(ascending=False)
disp_share = (disp_horas / disp_horas.sum()) * 100

# Top 10 Países
pais_resumen = (
    df_detalle.groupby(["Pais", "Region"], as_index=False)["Horas_Vistas"]
    .sum()
    .sort_values(by="Horas_Vistas", ascending=False)
    .head(10)
)
pais_resumen["Horas_M"] = pais_resumen["Horas_Vistas"] / 1e6
pais_resumen["Share_Global"] = (pais_resumen["Horas_M"] / total_horas_m) * 100

map_reg = {
    "Norteamérica": "NA",
    "Sudamérica": "SA",
    "Centroamérica y Caribe": "CA/Caribe",
    "Europa": "EU",
    "Asia": "Asia",
    "Oceanía": "OC",
}
pais_resumen["Etiqueta"] = pais_resumen.apply(
    lambda r: f"{r['Pais']} ({map_reg.get(r['Region'], r['Region'])})", axis=1
)

# Evolución horaria
df_top = df_detalle[df_detalle["Genero"].isin(["Acción", "Ciencia Ficción", "Documentales"])]
hourly = (
    df_top.groupby(["Hora_Inicio", "Genero"])["Horas_Vistas"]
    .sum()
    .reset_index()
)
hourly["Horas_M"] = hourly["Horas_Vistas"] / 1e6
paleta_generos = {"Acción": COLOR_PURPLE, "Ciencia Ficción": COLOR_BLUE, "Documentales": COLOR_GRAY}


def agregar_footer(fig, texto_izq="Fuente: Auditoria_Streaming_Global_360.xlsx (15,000 sesiones)"):
    fig.text(0.015, 0.012, texto_izq, fontsize=8.5, color="#b8b8d1", alpha=0.85)
    fig.text(
        0.985,
        0.012,
        "Ing. Juancito Peña · Auditoría de Streaming Global 360°",
        fontsize=8.5,
        color=TEXT_ACCENT,
        ha="right",
        fontweight="bold",
        alpha=0.9,
    )


# ==============================================================================
# 0. PORTADA EJECUTIVA PANORÁMICA 16:9 (DASHBOARD COMPLETO ESTÁTICO HD)
# ==============================================================================
def generar_portada():
    fig = plt.figure(figsize=(16, 9.5), dpi=180)
    fig.patch.set_facecolor(BG_DARK)
    gs = fig.add_gridspec(2, 2, width_ratios=[1.25, 1.1], height_ratios=[1.18, 1.1])

    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])
    ax3 = fig.add_subplot(gs[1, 0])
    ax4 = fig.add_subplot(gs[1, 1])

    # Panel 1: Heatmap
    sns.heatmap(
        df_matriz,
        annot=True,
        fmt=",d",
        cmap="Purples",
        linewidths=2.5,
        linecolor=BG_DARK,
        annot_kws={"size": 10.5, "weight": "bold"},
        cbar_kws={"label": "Miles de Horas"},
        ax=ax1,
    )
    for col_x, row_y, color in [(4, 0, COLOR_GOLD), (5, 0, COLOR_PINK), (6, 1, COLOR_BLUE)]:
        ax1.add_patch(patches.Rectangle((col_x, row_y), 1, 1, fill=False, edgecolor=color, lw=3.2))
    ax1.set_title("1. Mapa de Calor Semanal (Miles de Horas)", fontsize=12.5, fontweight="bold", pad=10, color=TEXT_ACCENT)
    ax1.set_xlabel("")
    ax1.set_ylabel("")
    ax1.tick_params(axis="x", labelsize=9.5, rotation=20)
    ax1.tick_params(axis="y", labelsize=9.5, rotation=0)

    # Panel 2: Evolución Horaria
    sns.lineplot(
        data=hourly,
        x="Hora_Inicio",
        y="Horas_M",
        hue="Genero",
        palette=paleta_generos,
        marker="o",
        linewidth=2.8,
        markersize=6.5,
        ax=ax2,
    )
    ax2.axvline("20:00", color=COLOR_GOLD, linestyle="--", linewidth=2, alpha=0.9)
    ax2.text("20:00", hourly["Horas_M"].max() * 0.90, "  PICO 8:00 PM", color=COLOR_GOLD, fontweight="bold", fontsize=9.5)
    ax2.set_facecolor(PANEL_BG)
    ax2.set_title(f"2. Evolución Horaria (Base: {total_sesiones:,} Sesiones)", fontsize=12.5, fontweight="bold", pad=10, color=TEXT_ACCENT)
    ax2.set_xlabel("Hora de Inicio", fontsize=9.5, fontweight="bold")
    ax2.set_ylabel("Horas Vistas (Millones)", fontsize=9.5, fontweight="bold")
    ax2.grid(True, linestyle=":", alpha=0.25)
    ax2.legend(title="Género", frameon=True, facecolor=BG_DARK, edgecolor=COLOR_PURPLE_DEEP, fontsize=8.5)

    # Panel 3: Dispositivos
    colores_disp = [COLOR_GOLD if i == 0 else COLOR_PURPLE_DEEP for i in range(len(disp_horas))]
    bars_disp = ax3.bar(disp_horas.index, disp_horas.values, color=colores_disp, edgecolor=TEXT_ACCENT, linewidth=1.2)
    offset_disp = disp_horas.max() * 0.03
    for bar, share in zip(bars_disp, disp_share.values):
        ax3.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + offset_disp,
            f"{bar.get_height():.2f}M\n({share:.1f}%)",
            ha="center",
            va="bottom",
            fontsize=9,
            fontweight="bold",
            color="white",
        )
    ax3.set_facecolor(PANEL_BG)
    ax3.set_ylim(0, disp_horas.max() * 1.25)
    ax3.set_title(f"3. Consumo por Dispositivo (Líder: {disp_horas.index[0]})", fontsize=12.5, fontweight="bold", pad=10, color=TEXT_ACCENT)
    ax3.set_ylabel("Horas Vistas (Millones)", fontsize=9.5, fontweight="bold")
    ax3.grid(True, axis="y", linestyle=":", alpha=0.25)

    # Panel 4: Top 10 Países
    pais_ord = pais_resumen.sort_values(by="Horas_M", ascending=True)
    colores_pais = [
        COLOR_PINK if i == len(pais_ord) - 1 else (COLOR_GOLD if i >= len(pais_ord) - 3 else COLOR_BLUE)
        for i in range(len(pais_ord))
    ]
    bars_pais = ax4.barh(pais_ord["Etiqueta"], pais_ord["Horas_M"], color=colores_pais, edgecolor=TEXT_ACCENT, linewidth=1.1)
    offset_pais = pais_ord["Horas_M"].max() * 0.02
    for bar in bars_pais:
        ax4.text(
            bar.get_width() + offset_pais,
            bar.get_y() + bar.get_height() / 2,
            f"{bar.get_width():.2f}M",
            ha="left",
            va="center",
            fontsize=9,
            fontweight="bold",
            color="white",
        )
    ax4.set_facecolor(PANEL_BG)
    ax4.set_xlim(0, pais_ord["Horas_M"].max() * 1.18)
    lider_pais = pais_resumen.iloc[0]["Pais"]
    ax4.set_title(f"4. Top 10 Audiencia Global (Líder: {lider_pais})", fontsize=12.5, fontweight="bold", pad=10, color=TEXT_ACCENT)
    ax4.set_xlabel("Horas Vistas (Millones)", fontsize=9.5, fontweight="bold")
    ax4.tick_params(axis="y", labelsize=9)
    ax4.grid(True, axis="x", linestyle=":", alpha=0.25)

    # Encabezado maestro + barra KPI
    fig.suptitle(
        "AUDITORÍA DE STREAMING GLOBAL 360° — DASHBOARD EJECUTIVO EN PYTHON",
        fontsize=17,
        fontweight="bold",
        color="white",
        y=0.975,
    )
    kpi_bar = (
        f"Sesiones Analizadas: {total_sesiones:,}   |   "
        f"Volumen Total: {total_horas_m:.2f}M Horas   |   "
        f"Mercados: {total_paises} Países   |   "
        f"Prime Time: 20:00 hrs   |   "
        f"Pantalla Líder: {disp_horas.index[0]} ({disp_share.iloc[0]:.1f}%)"
    )
    fig.text(
        0.5,
        0.935,
        kpi_bar,
        ha="center",
        fontsize=10.5,
        fontweight="bold",
        color=COLOR_GOLD,
        bbox=dict(boxstyle="round,pad=0.4", facecolor=PANEL_BG, edgecolor=COLOR_PURPLE_DEEP, lw=1.2),
    )
    agregar_footer(fig)
    plt.tight_layout(rect=[0.01, 0.03, 0.99, 0.91])
    out = os.path.join(ASSETS_DIR, "portada_auditoria_streaming_360.png")
    fig.savefig(out, dpi=180, facecolor=BG_DARK)
    plt.close(fig)
    return out


# ==============================================================================
# 1. GRÁFICO INDIVIDUAL 1 — MAPA DE CALOR SEMANAL (HEATMAP)
# ==============================================================================
def generar_grafico_1_heatmap():
    fig, ax = plt.subplots(figsize=(12, 6.8), dpi=180)
    fig.patch.set_facecolor(BG_DARK)

    sns.heatmap(
        df_matriz,
        annot=True,
        fmt=",d",
        cmap="Purples",
        linewidths=3,
        linecolor=BG_DARK,
        annot_kws={"size": 12.5, "weight": "bold"},
        cbar_kws={"label": "Miles de Horas Vistas", "shrink": 0.9},
        ax=ax,
    )

    destacados = [
        (4, 0, COLOR_GOLD, "Pre-Pico Viernes"),
        (5, 0, COLOR_PINK, "Pico Máximo Sábado"),
        (6, 1, COLOR_BLUE, "Relevo Domingo"),
    ]
    for col_x, row_y, color, _ in destacados:
        ax.add_patch(patches.Rectangle((col_x, row_y), 1, 1, fill=False, edgecolor=color, lw=4.0))

    ax.set_title(
        "GRÁFICO 1 · MAPA DE CALOR SEMANAL: CONSUMO POR GÉNERO Y DÍA",
        fontsize=14.5,
        fontweight="bold",
        pad=26,
        color="white",
    )
    fig.text(
        0.5,
        0.895,
        "Destacados: Viernes Acción (2,800k · Dorado)  |  Sábado Acción (3,400k · Rosa Neón)  |  Domingo Ciencia Ficción (3,100k · Azul)",
        ha="center",
        fontsize=10,
        color=TEXT_ACCENT,
        fontweight="bold",
    )
    ax.set_xlabel("Día de la Semana", fontsize=11, fontweight="bold", labelpad=10, color=TEXT_ACCENT)
    ax.set_ylabel("Género de Contenido", fontsize=11, fontweight="bold", labelpad=10, color=TEXT_ACCENT)
    ax.tick_params(axis="x", labelsize=11, rotation=0)
    ax.tick_params(axis="y", labelsize=11, rotation=0)

    agregar_footer(fig, "Hoja: 1_Matriz_Semanal (5 géneros × 7 días · Valores en miles de horas)")
    plt.tight_layout(rect=[0.01, 0.04, 0.99, 0.88])
    out = os.path.join(ASSETS_DIR, "01_heatmap_semanal_generos.png")
    fig.savefig(out, dpi=180, facecolor=BG_DARK)
    plt.close(fig)
    return out


# ==============================================================================
# 2. GRÁFICO INDIVIDUAL 2 — SERIE HORARIA Y PICO PRIME TIME
# ==============================================================================
def generar_grafico_2_horarios():
    fig, ax = plt.subplots(figsize=(12, 6.8), dpi=180)
    fig.patch.set_facecolor(BG_DARK)
    ax.set_facecolor(PANEL_BG)

    sns.lineplot(
        data=hourly,
        x="Hora_Inicio",
        y="Horas_M",
        hue="Genero",
        palette=paleta_generos,
        marker="o",
        linewidth=3.4,
        markersize=8.5,
        ax=ax,
    )

    # Sombreado de ventana Prime Time (19:00 a 21:00)
    horas_unicas = list(hourly["Hora_Inicio"].unique())
    if "19:00" in horas_unicas and "21:00" in horas_unicas:
        idx_19 = horas_unicas.index("19:00")
        idx_21 = horas_unicas.index("21:00")
        ax.axvspan(idx_19, idx_21, color=COLOR_GOLD, alpha=0.10, label="Ventana Prime Time (19:00–21:00)")

    ax.axvline("20:00", color=COLOR_GOLD, linestyle="--", linewidth=2.4, alpha=0.95)
    pico_max = hourly["Horas_M"].max()
    ax.annotate(
        "PICO GLOBAL PRIME TIME\n20:00 hrs (8:00 PM)",
        xy=("20:00", pico_max),
        xytext=(-130, -10),
        textcoords="offset points",
        color=COLOR_GOLD,
        fontweight="bold",
        fontsize=10.5,
        bbox=dict(boxstyle="round,pad=0.4", facecolor=BG_DARK, edgecolor=COLOR_GOLD, lw=1.4),
        arrowprops=dict(arrowstyle="->", color=COLOR_GOLD, lw=2),
    )

    # Etiquetas en el pico de las 20:00 para los 3 géneros
    pico_df = hourly[hourly["Hora_Inicio"] == "20:00"]
    for _, row in pico_df.iterrows():
        ax.text(
            "20:00",
            row["Horas_M"] + pico_max * 0.025,
            f"  {row['Horas_M']:.2f}M",
            color="white",
            fontsize=9.5,
            fontweight="bold",
            ha="left",
        )

    ax.set_title(
        f"GRÁFICO 2 · EVOLUCIÓN HORARIA DE CONSUMO (BASE: {total_sesiones:,} SESIONES)",
        fontsize=14.5,
        fontweight="bold",
        pad=24,
        color="white",
    )
    fig.text(
        0.5,
        0.895,
        "Convergencia simultánea de todos los géneros en el Prime Time nocturno (20:00 hrs) y caída posterior",
        ha="center",
        fontsize=10,
        color=TEXT_ACCENT,
        fontweight="bold",
    )
    ax.set_xlabel("Hora de Inicio de Sesión", fontsize=11, fontweight="bold", labelpad=10, color=TEXT_ACCENT)
    ax.set_ylabel("Horas Vistas (Millones)", fontsize=11, fontweight="bold", labelpad=10, color=TEXT_ACCENT)
    ax.set_ylim(0, pico_max * 1.15)
    ax.grid(True, linestyle=":", alpha=0.28)
    ax.legend(title="Género / Zona", frameon=True, facecolor=BG_DARK, edgecolor=COLOR_PURPLE_DEEP, fontsize=9.5, loc="upper left")

    agregar_footer(fig, "Hoja: 2_Streaming_Global · Franja horaria 12:00 a 23:00 hrs")
    plt.tight_layout(rect=[0.01, 0.04, 0.99, 0.88])
    out = os.path.join(ASSETS_DIR, "02_evolucion_horaria_prime_time.png")
    fig.savefig(out, dpi=180, facecolor=BG_DARK)
    plt.close(fig)
    return out


# ==============================================================================
# 3. GRÁFICO INDIVIDUAL 3 — BARRAS VERTICALES DE DISPOSITIVOS
# ==============================================================================
def generar_grafico_3_dispositivos():
    fig, ax = plt.subplots(figsize=(12, 6.8), dpi=180)
    fig.patch.set_facecolor(BG_DARK)
    ax.set_facecolor(PANEL_BG)

    colores_disp = [COLOR_GOLD if i == 0 else COLOR_PURPLE_DEEP for i in range(len(disp_horas))]
    bars = ax.bar(disp_horas.index, disp_horas.values, color=colores_disp, edgecolor=TEXT_ACCENT, linewidth=1.5, width=0.58)
    offset = disp_horas.max() * 0.025

    for i, (bar, share) in enumerate(zip(bars, disp_share.values)):
        etiqueta = f"{bar.get_height():.2f}M\n({share:.1f}%)"
        color_txt = COLOR_GOLD if i == 0 else "white"
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + offset,
            etiqueta,
            ha="center",
            va="bottom",
            fontsize=11,
            fontweight="bold",
            color=color_txt,
        )

    ax.set_ylim(0, disp_horas.max() * 1.24)
    ax.set_title(
        f"GRÁFICO 3 · CONSUMO GLOBAL POR DISPOSITIVO (LÍDER: {disp_horas.index[0].upper()})",
        fontsize=14.5,
        fontweight="bold",
        pad=24,
        color="white",
    )
    fig.text(
        0.5,
        0.895,
        f"{disp_horas.index[0]} concentra el {disp_share.iloc[0]:.1f}% de las horas vistas ({disp_horas.iloc[0]:.2f}M), superando ampliamente al segundo lugar ({disp_horas.index[1]})",
        ha="center",
        fontsize=10,
        color=TEXT_ACCENT,
        fontweight="bold",
    )
    ax.set_xlabel("Tipo de Pantalla / Dispositivo", fontsize=11, fontweight="bold", labelpad=10, color=TEXT_ACCENT)
    ax.set_ylabel("Horas Vistas (Millones)", fontsize=11, fontweight="bold", labelpad=10, color=TEXT_ACCENT)
    ax.tick_params(axis="x", labelsize=11.5)
    ax.grid(True, axis="y", linestyle=":", alpha=0.28)

    agregar_footer(fig, f"Hoja: 2_Streaming_Global · Volumen total analizado: {total_horas_m:.2f}M horas")
    plt.tight_layout(rect=[0.01, 0.04, 0.99, 0.88])
    out = os.path.join(ASSETS_DIR, "03_consumo_por_dispositivo.png")
    fig.savefig(out, dpi=180, facecolor=BG_DARK)
    plt.close(fig)
    return out


# ==============================================================================
# 4. GRÁFICO INDIVIDUAL 4 — BARRAS HORIZONTALES TOP 10 PAÍSES
# ==============================================================================
def generar_grafico_4_top10_paises():
    fig, ax = plt.subplots(figsize=(12, 7.2), dpi=180)
    fig.patch.set_facecolor(BG_DARK)
    ax.set_facecolor(PANEL_BG)

    pais_ord = pais_resumen.sort_values(by="Horas_M", ascending=True).reset_index(drop=True)
    colores_pais = [
        COLOR_PINK if i == len(pais_ord) - 1 else (COLOR_GOLD if i >= len(pais_ord) - 3 else COLOR_BLUE)
        for i in range(len(pais_ord))
    ]
    bars = ax.barh(pais_ord["Etiqueta"], pais_ord["Horas_M"], color=colores_pais, edgecolor=TEXT_ACCENT, linewidth=1.2, height=0.68)
    offset = pais_ord["Horas_M"].max() * 0.018

    for i, (bar, share) in enumerate(zip(bars, pais_ord["Share_Global"])):
        color_txt = COLOR_PINK if i == len(pais_ord) - 1 else (COLOR_GOLD if i >= len(pais_ord) - 3 else "white")
        ax.text(
            bar.get_width() + offset,
            bar.get_y() + bar.get_height() / 2,
            f"{bar.get_width():.2f}M  ({share:.1f}%)",
            ha="left",
            va="center",
            fontsize=10.5,
            fontweight="bold",
            color=color_txt,
        )

    ax.set_xlim(0, pais_ord["Horas_M"].max() * 1.24)
    lider = pais_resumen.iloc[0]["Pais"]
    top3 = ", ".join(pais_resumen["Pais"].head(3).tolist())
    ax.set_title(
        f"GRÁFICO 4 · TOP 10 AUDIENCIA GLOBAL POR PAÍS Y REGIÓN (LÍDER: {lider.upper()})",
        fontsize=14.2,
        fontweight="bold",
        pad=24,
        color="white",
    )
    fig.text(
        0.5,
        0.90,
        f"Podio Global: #1 Rosa Neón · #2–#3 Dorado · #4–#10 Azul Eléctrico   |   Top 3: {top3}",
        ha="center",
        fontsize=10,
        color=TEXT_ACCENT,
        fontweight="bold",
    )
    ax.set_xlabel("Horas Vistas (Millones) y Participación Global (%)", fontsize=11, fontweight="bold", labelpad=10, color=TEXT_ACCENT)
    ax.set_ylabel("")
    ax.tick_params(axis="y", labelsize=10.8)
    ax.grid(True, axis="x", linestyle=":", alpha=0.28)

    agregar_footer(fig, f"Hoja: 2_Streaming_Global · Top 10 de {total_paises} países analizados")
    plt.tight_layout(rect=[0.01, 0.04, 0.99, 0.885])
    out = os.path.join(ASSETS_DIR, "04_top10_paises_audiencia_global.png")
    fig.savefig(out, dpi=180, facecolor=BG_DARK)
    plt.close(fig)
    return out


if __name__ == "__main__":
    archivos = [
        generar_portada(),
        generar_grafico_1_heatmap(),
        generar_grafico_2_horarios(),
        generar_grafico_3_dispositivos(),
        generar_grafico_4_top10_paises(),
    ]

    resumen = {
        "total_sesiones": int(total_sesiones),
        "total_horas_m": round(float(total_horas_m), 2),
        "total_paises": int(total_paises),
        "total_generos": int(total_generos),
        "total_dispositivos": int(total_dispositivos),
        "dispositivos": [
            {"dispositivo": k, "horas_m": round(float(v), 2), "share_pct": round(float(disp_share[k]), 1)}
            for k, v in disp_horas.items()
        ],
        "top10_paises": [
            {
                "pais": r["Pais"],
                "region": r["Region"],
                "etiqueta": r["Etiqueta"],
                "horas_m": round(float(r["Horas_M"]), 2),
                "share_pct": round(float(r["Share_Global"]), 1),
            }
            for _, r in pais_resumen.iterrows()
        ],
        "pico_20h": [
            {"genero": r["Genero"], "horas_m": round(float(r["Horas_M"]), 2)}
            for _, r in hourly[hourly["Hora_Inicio"] == "20:00"].sort_values("Horas_M", ascending=False).iterrows()
        ],
        "archivos_generados": [os.path.basename(a) for a in archivos],
    }
    print(json.dumps(resumen, indent=2, ensure_ascii=False))
