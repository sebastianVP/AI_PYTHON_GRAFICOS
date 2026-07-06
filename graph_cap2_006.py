"""
figura_2_6_loss.py
==================
Figura 2.6 — Comportamiento asimétrico de la función
Weighted Focal Loss frente al Error Cuadrático Medio (MSE).

Requisito:  pip install matplotlib numpy
Uso:        python figura_2_6_loss.py
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np


# ================================================================
#  CONFIGURACIÓN  ← edita solo esta sección
# ================================================================

OUTPUT_FILE  = "Figura_2_6_Comportamiento_Asimetrico_Loss.png"
FIG_W, FIG_H = 26, 15
DPI          = 200

# Tamaños de fuente
FS_TITLE  = 22
FS_AXIS   = 17
FS_ANNOT  = 16
FS_LEGEND = 16
FS_CAP    = 14

# Colores
C_MSE = "#2C3E50"    # gris azulado — MSE
C_WFL = "#922B21"    # rojo óxido  — Weighted Focal Loss

TITULO = (
    "Figura 2.6. Comportamiento asimétrico de la función\n"
    "Weighted Focal Loss frente al Error Cuadrático Medio (MSE)."
)
CAPTION = (
    "Elaboración propia. La asimetría de la Weighted Focal Loss "
    "penaliza agresivamente las subestimaciones del índice S₄,\n"
    "mitigando el riesgo operativo en sistemas GNSS bajo condiciones "
    "de centelleo ionosférico."
)


# ================================================================
#  FUNCIÓN PRINCIPAL — no editar debajo de esta línea
# ================================================================

def draw_diagram():

    fig = plt.figure(figsize=(FIG_W, FIG_H))
    fig.patch.set_facecolor("#FFFFFF")

    # ── Título ───────────────────────────────────────────────
    ax_title = fig.add_axes([0, 0.88, 1, 0.12])
    ax_title.axis("off")
    ax_title.set_facecolor("#FFFFFF")
    ax_title.text(0.5, 0.55, TITULO,
                  ha="center", va="center", transform=ax_title.transAxes,
                  fontsize=FS_TITLE, fontweight="bold",
                  family="DejaVu Sans", color="#17202A", linespacing=1.5)
    ax_title.axhline(0.05, color="#BDC3C7", linewidth=2, xmin=0.03, xmax=0.97)

    # ── Gráfico principal ────────────────────────────────────
    ax = fig.add_axes([0.07, 0.11, 0.88, 0.74])
    ax.set_facecolor("#FDFEFE")
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.tick_params(left=False, bottom=False,
                   labelleft=False, labelbottom=False)

    C_GRID = "#ECF0F1"

    # ── Datos ────────────────────────────────────────────────
    e = np.linspace(-1.0, 1.0, 600)
    y_mse = e**2
    y_wfl = np.where(e < 0, 0.5 * np.abs(e)**2.5, 6.0 * e**2)

    # ── Grid de fondo ────────────────────────────────────────
    for gv in np.linspace(-1, 1, 9):
        ax.axvline(gv, color=C_GRID, linewidth=1, zorder=0)
    for gh in np.linspace(0, 6, 7):
        ax.axhline(gh, color=C_GRID, linewidth=1, zorder=0)

    # ── Curvas ───────────────────────────────────────────────
    ax.plot(e, y_mse, color=C_MSE, lw=3.5, linestyle="-",
            label=r"MSE  ($L = e^2$)", zorder=5)
    ax.plot(e, y_wfl, color=C_WFL, lw=4.0, linestyle="--",
            label=r"Weighted Focal Loss ($L_{WFL}$)", zorder=5)

    # ── Ejes cartesianos ─────────────────────────────────────
    ax.axhline(0, color="black", lw=1.5, zorder=4)
    ax.axvline(0, color="black", lw=1.5, zorder=4)

    ax.annotate("", xy=(1.07, 0), xytext=(-1.07, 0),
                arrowprops=dict(arrowstyle="-|>", color="black",
                                lw=1.8, mutation_scale=18), zorder=6)
    ax.annotate("", xy=(0, 6.5), xytext=(0, -0.3),
                arrowprops=dict(arrowstyle="-|>", color="black",
                                lw=1.8, mutation_scale=18), zorder=6)

    ax.text(1.10, 0, r"$e = y_{true} - y_{pred}$",
            ha="left", va="center", fontsize=FS_AXIS,
            fontweight="bold", family="DejaVu Sans", color="black")
    ax.text(0.03, 6.55, r"$L(e)$  (Pérdida)",
            ha="left", va="bottom", fontsize=FS_AXIS,
            fontweight="bold", family="DejaVu Sans", color="black")
    ax.text(-0.04, -0.25, r"$0$",
            ha="right", va="top", fontsize=16,
            fontweight="bold", family="DejaVu Sans")

    for xm in [-1.0, -0.5, 0.5, 1.0]:
        ax.plot(xm, 0, "|", color="black", ms=8, mew=1.5)
        ax.text(xm, -0.25, f"{xm:+.1f}", ha="center", va="top",
                fontsize=13, family="DejaVu Sans", color="#555")

    # ── Región derecha — Subestimación ───────────────────────
    ax.fill_betweenx([0, 6.2], 0, 1.0, alpha=0.06, color=C_WFL, zorder=1)
    ax.text(0.55, 5.6,
            "SUBESTIMACIÓN\n" r"($e > 0$) — Riesgo GNSS",
            ha="center", va="top", fontsize=FS_ANNOT,
            fontweight="bold", family="DejaVu Sans", color=C_WFL,
            bbox=dict(facecolor="white", edgecolor=C_WFL,
                      linewidth=1.8, boxstyle="round,pad=0.5", alpha=0.95))
    ax.annotate("Alta Penalización\n(Agresivo)",
                xy=(0.72, 5.18), xytext=(0.52, 4.1),
                ha="center", fontsize=FS_ANNOT, fontweight="bold",
                family="DejaVu Sans", color=C_WFL,
                arrowprops=dict(arrowstyle="-|>", color=C_WFL,
                                lw=2, mutation_scale=16))

    # ── Región izquierda — Sobreestimación ───────────────────
    ax.fill_betweenx([0, 6.2], -1.0, 0, alpha=0.06, color=C_MSE, zorder=1)
    ax.text(-0.55, 5.6,
            "SOBREESTIMACIÓN\n" r"($e < 0$) — Falsa Alarma",
            ha="center", va="top", fontsize=FS_ANNOT,
            fontweight="bold", family="DejaVu Sans", color=C_MSE,
            bbox=dict(facecolor="white", edgecolor=C_MSE,
                      linewidth=1.8, boxstyle="round,pad=0.5", alpha=0.95))
    ax.annotate("Baja Penalización\n(Suave)",
                xy=(-0.65, 2.28), xytext=(-0.45, 3.5),
                ha="center", fontsize=FS_ANNOT, fontweight="bold",
                family="DejaVu Sans", color=C_MSE,
                arrowprops=dict(arrowstyle="-|>", color=C_MSE,
                                lw=2, mutation_scale=16))

    ax.set_xlim(-1.12, 1.22)
    ax.set_ylim(-0.5, 7.0)

    # ── Leyenda ──────────────────────────────────────────────
    leg = ax.legend(loc="lower right", fontsize=FS_LEGEND,
                    prop={"family": "DejaVu Sans",
                          "weight": "bold", "size": FS_LEGEND},
                    framealpha=0.97, edgecolor="#BDC3C7",
                    facecolor="white", labelspacing=0.8,
                    borderpad=0.8, handlelength=2.5)
    for line in leg.get_lines():
        line.set_linewidth(3.5)

    # ── Caption ──────────────────────────────────────────────
    ax_cap = fig.add_axes([0, 0, 1, 0.09])
    ax_cap.axis("off")
    ax_cap.set_facecolor("#FFFFFF")
    ax_cap.text(0.5, 0.6, CAPTION,
                ha="center", va="center", transform=ax_cap.transAxes,
                fontsize=FS_CAP, family="DejaVu Sans",
                style="italic", color="#555555", linespacing=1.5)

    # ── Guardar ──────────────────────────────────────────────
    plt.savefig(OUTPUT_FILE, dpi=DPI,
                bbox_inches="tight", facecolor="white")
    plt.close()
    print(f"✔  Guardado: {OUTPUT_FILE}")


if __name__ == "__main__":
    draw_diagram()