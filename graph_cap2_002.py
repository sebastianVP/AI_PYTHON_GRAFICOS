"""
figura_2_2_RTI.py
=================
Figura 2.2 — Mecanismo de la Inestabilidad de Rayleigh-Taylor (RTI)
en la ionósfera ecuatorial.

Requisito:  pip install matplotlib
Uso:        python figura_2_2_RTI.py
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches


# ================================================================
#  CONFIGURACIÓN  ← edita solo esta sección
# ================================================================

OUTPUT_FILE  = "Figura_2_2_RTI.png"
FIG_W, FIG_H = 30, 16     # pulgadas
DPI          = 200

# Tamaños de fuente
FS_TITLE  = 23   # título principal
FS_HEADER = 22   # encabezado de cada panel
FS_BODY   = 26   # texto de los puntos ← sube/baja aquí
FS_CAP    = 15   # caption inferior

# Colores
C_ESTABLE = "#2471A3"
C_INICIO  = "#CA6F1E"
C_BURBUJA = "#B03A2E"

TITULO = (
    "Figura 2.2. Mecanismo de la Inestabilidad de Rayleigh-Taylor (RTI)\n"
    "en la ionósfera ecuatorial."
)
CAPTION = "Elaboración propia basada en la dinámica del plasma ecuatorial."

# ── Contenido de los paneles ─────────────────────────────────────
# Regla: con FS_BODY=26 usa máximo 3 líneas por punto.
# Si bajas la fuente puedes agregar más texto por punto.
# Usa \n para controlar exactamente los saltos de línea.

PANELS = [
    {
        "color": C_ESTABLE,
        "title": "a) ESTADO ESTABLE\n(Pre-inestabilidad)",
        "pts": [
            "Plasma denso (Región F)\nsobre plasma menos\ndenso (Región E).",
            "Capas ionosféricas\nplanas y estratificadas\nhorizontalmente.",
            "Sistema gravitacional\nen equilibrio inicial\nnocturno estable.",
        ],
    },
    {
        "color": C_INICIO,
        "title": "b) INICIACIÓN\nDE LA PERTURBACIÓN",
        "pts": [
            "Deriva vertical E×B\neleva la ionosfera\nhacia arriba.",
            "Perturbación crece\nen la base inferior\nde la Región F.",
            "Gradiente invertido\nse vuelve inestable\nante la gravedad.",
        ],
    },
    {
        "color": C_BURBUJA,
        "title": "c) FORMACIÓN DE BURBUJA\n(Centelleo S₄)",
        "pts": [
            "Plasma asciende y\nforma una 'burbuja'\no Depleción.",
            "Turbulencia severa\nen los bordes de\nla estructura.",
            "Señales GNSS con\ndifracción y centelleo\n(S₄ ≥ 0.6).",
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
    ax.set_facecolor("#F4F6F7")
    ax.axis("off")

    # Layout vertical
    CAPTION_H = 0.055
    TITLE_TOP = 0.97
    TITLE_H   = 0.085
    SEP_Y     = TITLE_TOP - TITLE_H - 0.01
    PANEL_TOP = SEP_Y - 0.022
    PANEL_BOT = CAPTION_H + 0.04
    PANEL_H   = PANEL_TOP - PANEL_BOT
    HEADER_H  = 0.13

    # Layout horizontal
    MAR   = 0.022
    GAP   = 0.018
    COL_W = (1 - 2*MAR - (N-1)*GAP) / N
    col_x = [MAR + i*(COL_W+GAP) for i in range(N)]

    # Título
    ax.text(0.5, TITLE_TOP - TITLE_H/2, TITULO,
            color="#17202A", ha="center", va="center",
            fontsize=FS_TITLE, fontweight="bold", family="DejaVu Sans",
            multialignment="center", linespacing=1.6)

    ax.plot([MAR, 1-MAR], [SEP_Y, SEP_Y], color="#BDC3C7", linewidth=2)

    # Flechas entre paneles
    arrow_y = PANEL_BOT + PANEL_H * 0.48
    for i in range(N-1):
        ax.annotate("",
            xy=(col_x[i+1] - 0.003, arrow_y),
            xytext=(col_x[i] + COL_W + 0.003, arrow_y),
            arrowprops=dict(arrowstyle="-|>", color="#95A5A6",
                            lw=3.5, mutation_scale=32))

    # Paneles
    for i, p in enumerate(PANELS):
        x0 = col_x[i]

        # Sombra
        ax.add_patch(patches.Rectangle(
            (x0+0.004, PANEL_BOT-0.004), COL_W, PANEL_H,
            facecolor="#BBBBBB", edgecolor="none", alpha=0.22, zorder=0))

        # Cuerpo blanco con borde
        ax.add_patch(patches.Rectangle(
            (x0, PANEL_BOT), COL_W, PANEL_H,
            facecolor="white", edgecolor=p["color"], linewidth=3, zorder=1))

        # Header coloreado
        ax.add_patch(patches.Rectangle(
            (x0, PANEL_TOP - HEADER_H), COL_W, HEADER_H,
            facecolor=p["color"], edgecolor="none", zorder=2))
        ax.text(x0 + COL_W/2, PANEL_TOP - HEADER_H/2, p["title"],
                color="white", ha="center", va="center",
                fontsize=FS_HEADER, fontweight="bold", family="DejaVu Sans",
                multialignment="center", linespacing=1.45, zorder=3)

        # Bullets en zonas iguales
        b_top  = PANEL_TOP - HEADER_H
        b_h    = b_top - PANEL_BOT
        n_pts  = len(p["pts"])
        zone_h = b_h / n_pts

        for j, pt in enumerate(p["pts"]):
            ztop = b_top - j * zone_h
            zctr = ztop - zone_h / 2

            if j > 0:
                ax.plot([x0+0.02, x0+COL_W-0.02], [ztop, ztop],
                        color=p["color"], alpha=0.3, linewidth=1.5, zorder=2)

            bs = 0.028
            bx = x0 + 0.038
            ax.add_patch(patches.FancyBboxPatch(
                (bx-bs/2, zctr-bs/2), bs, bs,
                boxstyle="round,pad=0.001,rounding_size=0.005",
                facecolor=p["color"], edgecolor="none", zorder=4))

            ax.text(x0 + 0.082, zctr, pt,
                    color="#2C3E50", ha="left", va="center",
                    fontsize=FS_BODY, family="DejaVu Sans",
                    linespacing=1.55, zorder=4)

        # Círculo numerado
        cx = x0 + COL_W/2
        cy = PANEL_BOT - 0.032
        ax.add_patch(plt.Circle((cx, cy), 0.028, color=p["color"], zorder=5))
        ax.text(cx, cy, str(i+1), color="white", ha="center", va="center",
                fontsize=14, fontweight="bold", family="DejaVu Sans", zorder=6)

    # Caption
    ax.text(0.5, CAPTION_H/2, CAPTION,
            color="#7F8C8D", ha="center", va="center",
            fontsize=FS_CAP, family="DejaVu Sans", style="italic")

    plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
    plt.savefig(OUTPUT_FILE, dpi=DPI, bbox_inches="tight", facecolor="#F4F6F7")
    plt.close()
    print(f"✔  Guardado: {OUTPUT_FILE}")


if __name__ == "__main__":
    draw_diagram()