"""
figura_2_4_LSTM.py
==================
Figura 2.4 — Comparativa topológica de arquitecturas recurrentes:
LSTM Simple, Bi-LSTM y Stacked LSTM.

Requisito:  pip install matplotlib
Uso:        python figura_2_4_LSTM.py
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches


# ================================================================
#  CONFIGURACIÓN  ← edita solo esta sección
# ================================================================

OUTPUT_FILE  = "Figura_2_4_RNN_Architecture_Comparison.png"
FIG_W, FIG_H = 30, 16
DPI          = 200

# Tamaños de fuente
FS_TITLE  = 20
FS_HEADER = 18
FS_BODY   = 17
FS_TOPO   = 13   # etiquetas dentro de los bloques (L1, L2, FW, BW)
FS_CAP    = 13

# Colores de cada arquitectura
C_SIMPLE  = "#2471A3"   # azul
C_BILSTM  = "#1E8449"   # verde
C_STACKED = "#C0392B"   # rojo

# Fracción vertical del panel dedicada a topología vs. bullets
TOPO_FRAC = 0.52   # parte superior → diagrama topológico
TEXT_FRAC = 0.48   # parte inferior → puntos descriptivos

TITULO = (
    "Figura 2.4. Comparativa topológica de arquitecturas recurrentes:\n"
    "LSTM Simple, Bi-LSTM y Stacked LSTM."
)
CAPTION = "Diagrama de bloques que contrasta las tres arquitecturas recurrentes analizadas."

# ── Contenido de los paneles ─────────────────────────────────────
# "topo" puede ser: "simple" | "bilstm" | "stacked"
# "pts"  : máximo 3 puntos con \n para controlar saltos de línea

PANELS = [
    {
        "color"  : C_SIMPLE,
        "color_b": "#D6EAF8",
        "topo_c" : "#AED6F1",
        "title"  : "a) LSTM Simple (Vanilla)",
        "topo"   : "simple",
        "pts"    : [
            "Capa recurrente única.\nFlujo de información\nunidireccional.",
            "Contexto solo pasado\nhacia futuro.",
            "Parámetros: ~23,000.",
        ],
    },
    {
        "color"  : C_BILSTM,
        "color_b": "#D4EFDF",
        "topo_c" : "#A9DFBF",
        "title"  : "b) Bi-LSTM (Bidireccional)",
        "topo"   : "bilstm",
        "pts"    : [
            "Dos capas recurrentes\nindependientes (Forward\ny Backward).",
            "Secuencia pasado-futuro\ny futuro-pasado.",
            "Parámetros: ~45,800.",
        ],
    },
    {
        "color"  : C_STACKED,
        "color_b": "#F9EBEA",
        "topo_c" : "#F5B7B1",
        "title"  : "c) Stacked LSTM (Apilada)",
        "topo"   : "stacked",
        "pts"    : [
            "Múltiples capas\nrecurrentes en serie.\nDinámica no-lineal.",
            "Parámetros: ~130,000\n(128/64 unidades).",
            "Mejor Modelo:\nNivel de Alerta Máximo.",
        ],
    },
]


# ================================================================
#  FUNCIÓN PRINCIPAL — no editar debajo de esta línea
# ================================================================

def draw_diagram():
    N = len(PANELS)

    fig, ax = plt.subplots(figsize=(FIG_W, FIG_H))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_facecolor("#F8F9FA")
    ax.axis("off")

    # Layout vertical
    CAPTION_H = 0.055
    TITLE_TOP = 0.975
    TITLE_H   = 0.075
    SEP_Y     = TITLE_TOP - TITLE_H - 0.008
    PANEL_TOP = SEP_Y - 0.02
    PANEL_BOT = CAPTION_H + 0.04
    PANEL_H   = PANEL_TOP - PANEL_BOT
    HEADER_H  = 0.10

    # Layout horizontal
    MAR   = 0.020
    GAP   = 0.016
    COL_W = (1 - 2*MAR - (N-1)*GAP) / N
    col_x = [MAR + i*(COL_W+GAP) for i in range(N)]

    # ── Título ───────────────────────────────────────────────
    ax.text(0.5, TITLE_TOP - TITLE_H/2, TITULO,
            color="#17202A", ha="center", va="center",
            fontsize=FS_TITLE, fontweight="bold", family="DejaVu Sans",
            multialignment="center", linespacing=1.5)

    ax.plot([MAR, 1-MAR], [SEP_Y, SEP_Y], color="#BDC3C7", linewidth=1.8)

    # ── Helpers ──────────────────────────────────────────────
    def lstm_block(cx, cy, label, bcolor, border, w=0.055, h=0.09):
        ax.add_patch(patches.FancyBboxPatch(
            (cx-w/2, cy-h/2), w, h,
            boxstyle="round,pad=0.005,rounding_size=0.008",
            facecolor=bcolor, edgecolor=border, linewidth=2, zorder=8))
        ax.text(cx, cy, label, ha="center", va="center",
                fontsize=FS_TOPO, fontweight="bold",
                family="DejaVu Sans", color="#1A2530", zorder=9)

    def arrow(x0, y0, x1, y1, color="#555555", style="-|>"):
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                    arrowprops=dict(arrowstyle=style, color=color,
                                   lw=2, mutation_scale=14), zorder=7)

    # ── Paneles ──────────────────────────────────────────────
    for i, p in enumerate(PANELS):
        x0 = col_x[i]
        cx = x0 + COL_W / 2

        # Sombra
        ax.add_patch(patches.Rectangle(
            (x0+0.004, PANEL_BOT-0.004), COL_W, PANEL_H,
            facecolor="#BBBBBB", edgecolor="none", alpha=0.20, zorder=0))

        # Cuerpo
        ax.add_patch(patches.Rectangle(
            (x0, PANEL_BOT), COL_W, PANEL_H,
            facecolor="white", edgecolor=p["color"], linewidth=2.5, zorder=1))

        # Header
        ax.add_patch(patches.Rectangle(
            (x0, PANEL_TOP-HEADER_H), COL_W, HEADER_H,
            facecolor=p["color"], edgecolor="none", zorder=2))
        ax.text(cx, PANEL_TOP-HEADER_H/2, p["title"],
                color="white", ha="center", va="center",
                fontsize=FS_HEADER, fontweight="bold",
                family="DejaVu Sans", zorder=3)

        # ── Zona topológica ──────────────────────────────────
        topo_top = PANEL_TOP - HEADER_H
        topo_bot = PANEL_BOT + PANEL_H * TEXT_FRAC
        topo_mid = (topo_top + topo_bot) / 2

        ax.add_patch(patches.Rectangle(
            (x0+0.01, topo_bot), COL_W-0.02, topo_top-topo_bot,
            facecolor=p["color_b"], edgecolor="none", alpha=0.5, zorder=1))

        ax.text(cx, topo_bot+0.015, r"$x_t$",
                ha="center", va="bottom", fontsize=14,
                fontweight="bold", family="DejaVu Sans", zorder=8)
        ax.text(cx, topo_top-0.015, r"$h_t$",
                ha="center", va="top", fontsize=14,
                fontweight="bold", family="DejaVu Sans", zorder=8)

        if p["topo"] == "simple":
            arrow(cx, topo_bot+0.05, cx, topo_mid-0.045)
            lstm_block(cx, topo_mid, "L1", p["topo_c"], p["color"])
            arrow(cx, topo_mid+0.045, cx, topo_top-0.04)
            ax.annotate("", xy=(cx+0.07, topo_mid),
                        xytext=(cx-0.07, topo_mid),
                        arrowprops=dict(arrowstyle="<->", color=p["color"],
                                       lw=1.8, mutation_scale=12), zorder=7)

        elif p["topo"] == "bilstm":
            gap = 0.075
            y_fw, y_bw = topo_mid+gap, topo_mid-gap
            arrow(cx, topo_bot+0.05, cx, y_bw-0.045)
            lstm_block(cx, y_fw, "FW", p["topo_c"], p["color"])
            lstm_block(cx, y_bw, "BW", p["topo_c"], p["color"])
            arrow(cx, y_bw+0.045, cx, y_fw-0.045)
            arrow(cx, y_fw+0.045, cx, topo_top-0.055)
            ax.annotate("", xy=(cx+0.08, y_fw), xytext=(cx-0.08, y_fw),
                        arrowprops=dict(arrowstyle="->", color=p["color"],
                                       lw=1.8, mutation_scale=12), zorder=7)
            ax.annotate("", xy=(cx-0.08, y_bw), xytext=(cx+0.08, y_bw),
                        arrowprops=dict(arrowstyle="->", color=p["color"],
                                       lw=1.8, mutation_scale=12), zorder=7)
            ax.text(cx, topo_top-0.055, r"$[h_t^{FW};h_t^{BW}]$",
                    ha="center", va="top", fontsize=11,
                    fontweight="bold", family="DejaVu Sans", zorder=8)

        elif p["topo"] == "stacked":
            gap = 0.08
            y_l1, y_l2 = topo_mid-gap, topo_mid+gap
            arrow(cx, topo_bot+0.05, cx, y_l1-0.045)
            lstm_block(cx, y_l1, "L1", p["topo_c"], p["color"])
            arrow(cx, y_l1+0.045, cx, y_l2-0.045)
            lstm_block(cx, y_l2, "L2", p["topo_c"], p["color"])
            arrow(cx, y_l2+0.045, cx, topo_top-0.04)
            for yy in [y_l1, y_l2]:
                ax.annotate("", xy=(cx+0.075, yy), xytext=(cx-0.075, yy),
                            arrowprops=dict(arrowstyle="<->", color=p["color"],
                                           lw=1.8, mutation_scale=12), zorder=7)

        # ── Bullets ──────────────────────────────────────────
        b_top  = topo_bot
        b_h    = b_top - PANEL_BOT
        n_pts  = len(p["pts"])
        zone_h = b_h / n_pts

        for j, pt in enumerate(p["pts"]):
            ztop = b_top - j * zone_h
            zctr = ztop - zone_h / 2

            if j > 0:
                ax.plot([x0+0.02, x0+COL_W-0.02], [ztop, ztop],
                        color=p["color"], alpha=0.3, linewidth=1.2, zorder=2)

            bs = 0.020
            bx = x0 + 0.032
            ax.add_patch(patches.FancyBboxPatch(
                (bx-bs/2, zctr-bs/2), bs, bs,
                boxstyle="round,pad=0.001,rounding_size=0.004",
                facecolor=p["color"], edgecolor="none", zorder=4))

            ax.text(x0+0.065, zctr, pt,
                    color="#2C3E50", ha="left", va="center",
                    fontsize=FS_BODY, family="DejaVu Sans",
                    linespacing=1.5, zorder=4)

    # ── Caption ──────────────────────────────────────────────
    ax.text(0.5, CAPTION_H/2, CAPTION,
            color="#7F8C8D", ha="center", va="center",
            fontsize=FS_CAP, family="DejaVu Sans", style="italic")

    plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
    plt.savefig(OUTPUT_FILE, dpi=DPI, bbox_inches="tight", facecolor="#F8F9FA")
    plt.close()
    print(f"✔  Guardado: {OUTPUT_FILE}")


if __name__ == "__main__":
    draw_diagram()