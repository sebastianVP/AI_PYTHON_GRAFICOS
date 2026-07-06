"""
figura_1_2_impactos_FINAL.py
============================
Figura 1.2 — Interrelación de impactos científico, tecnológico
y socioeconómico de la investigación.

Requisito:  pip install matplotlib
Uso:        python figura_1_2_impactos_FINAL.py
"""

import matplotlib
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# ================================================================
#  CONFIGURACIÓN  ← edita solo esta sección
# ================================================================

OUTPUT_FILE  = "figura_1_2_impactos.png"
FIG_W, FIG_H = 26, 15    # pulgadas — más grande = letras más legibles
DPI          = 200        # resolución (150 rápido, 200-300 para tesis)

# Tamaños de fuente
FS_TITLE  = 20    # banner principal
FS_HEADER = 18    # encabezados de columna
FS_BODY   = 16    # texto de los puntos  ← aumenta aquí si aún lo ves pequeño
FS_CAP    = 13    # caption inferior

# Márgenes (en coordenadas 0..1)
MARGEN = 0.018
GAP    = 0.012    # separación entre columnas

# ── Texto del banner ────────────────────────────────────────────
TITULO = (
    "DESARROLLO DE UN SISTEMA DE PRONÓSTICO DEL CENTELLEO IONOSFÉRICO SOBRE EL PERÚ\n"
    "UTILIZANDO MACHINE LEARNING PARA LA MITIGACIÓN DE PERTURBACIONES EN SEÑALES SATELITALES"
)

# ── Caption inferior ────────────────────────────────────────────
CAPTION = (
    "Figura 1.2. Interrelación de los impactos científico, tecnológico "
    "y socioeconómico de la investigación."
)

# ── Contenido de las columnas ───────────────────────────────────
# IMPORTANTE: el texto de cada punto ("pts") usa \n para forzar saltos
# de línea manualmente — así controlas exactamente cómo se distribuye
# el texto dentro de cada zona. Ajusta los \n si cambias el tamaño
# de fuente o el tamaño del lienzo.
#
#   color_h  : color del header y los bullets (hex)
#   color_b  : color del fondo del cuerpo     (hex)

COLUMNS = [
    {
        "color_h": "#2471A3",   # azul
        "color_b": "#D6EAF8",
        "title"  : "IMPACTO CIENTÍFICO\n(Conocimiento)",
        "pts": [
            "Comprensión avanzada de la\ndinámica de burbujas de plasma\necuatoriales sobre Perú.",
            "Innovación con Deep Learning\n(Stacked LSTM) aplicado al\nclima espacial.",
            "Weighted Focal Loss para\nregresión en series temporales\ndesbalanceadas.",
            "Benchmark de arquitecturas\nrecurrentes bajo condiciones\nde máximo solar.",
        ],
    },
    {
        "color_h": "#1E8449",   # verde
        "color_b": "#D4EFDF",
        "title"  : "IMPACTO TECNOLÓGICO\n(Aplicación)",
        "pts": [
            "Sistema de Alerta Temprana\ncon horizonte de pronóstico\nde 10 minutos.",
            "Pipeline ETL automatizado\nintegrando fuentes locales\ny globales.",
            "Optimización temporal\n(lookback 70 min) para\npronóstico multi-paso.",
            "Dashboard de monitoreo\nen tiempo real del índice\nS4 (ROJ/LISN).",
        ],
    },
    {
        "color_h": "#BA4A00",   # naranja oscuro
        "color_b": "#FAE5D3",
        "title"  : "IMPACTO SOCIOECONÓMICO\n(Soberanía y Seguridad)",
        "pts": [
            "Mitigación de perturbaciones\nGNSS (S4 ≥ 0.6) en\ninfraestructuras críticas.",
            "Protección en Aviación Civil,\nMinería y Agricultura\nde Precisión.",
            "Soberanía Digital Nacional\nen monitoreo de activos\nespaciales (IGP).",
            "Reducción de pérdidas\neconómicas por errores de\nposicionamiento y Cycle Slips.",
        ],
    },
]


# ================================================================
#  FUNCIÓN PRINCIPAL — no necesitas editar nada debajo de esta línea
# ================================================================

def draw_diagram():
    N = len(COLUMNS)

    fig, ax = plt.subplots(figsize=(FIG_W, FIG_H))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_facecolor("#F2F3F4")
    ax.axis("off")

    # ── Zonas verticales (coordenadas normalizadas 0..1) ────
    CAPTION_H = 0.055
    BANNER_Y  = 0.885
    BANNER_H  = 0.115
    LINE_SEP  = 0.016
    HEADER_H  = 0.115
    HEADER_Y  = BANNER_Y - LINE_SEP - HEADER_H
    BODY_Y    = CAPTION_H
    BODY_H    = HEADER_Y - BODY_Y

    # ── Zonas horizontales ──────────────────────────────────
    COL_W = (1 - 2 * MARGEN - (N - 1) * GAP) / N
    col_x  = [MARGEN + i * (COL_W + GAP) for i in range(N)]
    col_cx = [x + COL_W / 2 for x in col_x]

    # ── Banner ──────────────────────────────────────────────
    ax.add_patch(patches.Rectangle(
        (0, BANNER_Y), 1, BANNER_H,
        facecolor="#1C2833", edgecolor="black", linewidth=2
    ))
    ax.text(0.5, BANNER_Y + BANNER_H / 2, TITULO,
            color="white", ha="center", va="center",
            fontsize=FS_TITLE, fontweight="bold", family="DejaVu Sans",
            multialignment="center", linespacing=1.65)

    # ── Líneas punteadas banner → headers ───────────────────
    for cx in col_cx:
        ax.plot([cx, cx], [BANNER_Y, HEADER_Y + HEADER_H],
                color="#666666", linestyle=(0, (4, 3)), linewidth=2)

    # ── Columnas ────────────────────────────────────────────
    for i, col in enumerate(COLUMNS):
        x0 = col_x[i]

        # Sombra
        ax.add_patch(patches.Rectangle(
            (x0 + 0.003, BODY_Y - 0.003),
            COL_W, BODY_H + HEADER_H + LINE_SEP,
            facecolor="#AAAAAA", edgecolor="none", alpha=0.18, zorder=0
        ))

        # Header
        ax.add_patch(patches.Rectangle(
            (x0, HEADER_Y), COL_W, HEADER_H,
            facecolor=col["color_h"], edgecolor="white", linewidth=2, zorder=1
        ))
        ax.text(x0 + COL_W / 2, HEADER_Y + HEADER_H / 2,
                col["title"],
                color="white", ha="center", va="center",
                fontsize=FS_HEADER, fontweight="bold", family="DejaVu Sans",
                multialignment="center", linespacing=1.5, zorder=2)

        # Cuerpo
        ax.add_patch(patches.Rectangle(
            (x0, BODY_Y), COL_W, BODY_H,
            facecolor=col["color_b"], edgecolor=col["color_h"],
            linewidth=2, zorder=1
        ))

        # Bullet points — una zona igual por punto
        n_pts  = len(col["pts"])
        zone_h = BODY_H / n_pts

        for j, pt in enumerate(col["pts"]):
            ztop = BODY_Y + BODY_H - j * zone_h
            zbot = ztop - zone_h
            zctr = (ztop + zbot) / 2   # centro vertical de la zona

            # Línea separadora entre zonas
            if j > 0:
                ax.plot([x0 + 0.018, x0 + COL_W - 0.018],
                        [ztop, ztop],
                        color=col["color_h"], alpha=0.4, linewidth=1.5, zorder=2)

            # Bullet cuadrado redondeado
            bs = 0.022
            bx = x0 + 0.028
            ax.add_patch(patches.FancyBboxPatch(
                (bx - bs/2, zctr - bs/2), bs, bs,
                boxstyle="round,pad=0.001,rounding_size=0.004",
                facecolor=col["color_h"], edgecolor="none", zorder=3
            ))

            # Texto centrado verticalmente en la zona
            ax.text(x0 + 0.062, zctr, pt,
                    color="#1A2530", ha="left", va="center",
                    fontsize=FS_BODY, family="DejaVu Sans",
                    linespacing=1.55, zorder=3)

    # ── Caption ─────────────────────────────────────────────
    ax.text(0.5, CAPTION_H / 2, CAPTION,
            color="#333333", ha="center", va="center",
            fontsize=FS_CAP, fontweight="bold", family="DejaVu Sans",
            style="italic")

    # ── Guardar ─────────────────────────────────────────────
    plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
    plt.savefig(OUTPUT_FILE, dpi=DPI, bbox_inches="tight", facecolor="#F2F3F4")
    plt.close()
    print(f"✔  Imagen guardada: {OUTPUT_FILE}")


if __name__ == "__main__":
    draw_diagram()