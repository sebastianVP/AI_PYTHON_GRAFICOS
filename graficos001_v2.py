import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Circle, Ellipse
from matplotlib.lines import Line2D
import matplotlib.patheffects as pe
import os

# ── Estilo global ──────────────────────────────────────────────────────────────
plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'axes.facecolor': '#0a0e1f',
    'figure.facecolor': '#0a0e1f',
    'text.color': 'white',
})

# ── Figura ─────────────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(13, 10))
fig.patch.set_facecolor('#0a0e1f')
ax.set_facecolor('#0a0e1f')

# ── Paleta ─────────────────────────────────────────────────────────────────────
C_EARTH     = '#1a6fbf'
C_IONOS     = '#4da6ff'
C_FREGION   = '#00c8ff'
C_BUBBLE    = '#ff6b35'
C_IDEAL     = '#00ff99'
C_REFRACTED = '#ff2222'
C_SAT       = '#ffe066'
C_EQUATOR   = '#aaaaaa'

# ── Fondo estrellado ───────────────────────────────────────────────────────────
rng = np.random.default_rng(42)
stars_x = rng.uniform(-5, 5, 120)
stars_y = rng.uniform(-2.8, 5.5, 120)
ax.scatter(stars_x, stars_y, s=rng.uniform(0.5, 3, 120),
           c='white', alpha=rng.uniform(0.2, 0.7, 120), zorder=0)

# ── Tierra ─────────────────────────────────────────────────────────────────────
earth = Circle((0, 0), 1.0, color=C_EARTH, zorder=5, linewidth=2, ec='#5ab4ff')
ax.add_patch(earth)

for r, alpha in zip(np.linspace(1.0, 1.15, 8), np.linspace(0.18, 0.0, 8)):
    ax.add_patch(Circle((0, 0), r, color=C_IONOS, alpha=alpha, zorder=4, linewidth=0))

ax.text(0, -0.05, 'TIERRA', ha='center', va='center',
        fontsize=13, fontweight='bold', zorder=6)

# ── Región F ───────────────────────────────────────────────────────────────────
theta = np.linspace(0, 2*np.pi, 360)
for r, alpha in zip([1.25, 1.40, 1.55, 1.70, 1.75], [0.12, 0.10, 0.08, 0.06, 0.0]):
    ax.fill(r*np.cos(theta), r*np.sin(theta),
            color=C_FREGION, alpha=alpha, zorder=2)

ax.add_patch(Circle((0, 0), 1.75, fill=False, ec=C_FREGION,
                    linestyle='--', linewidth=1.5, zorder=3))
ax.add_patch(Circle((0, 0), 1.25, fill=False, ec=C_FREGION,
                    linestyle=':', linewidth=1.2, zorder=3))

ax.text(1.35, 1.35, 'Región F\n(~300–600 km)',
        fontsize=9, color=C_FREGION, ha='center', va='center',
        bbox=dict(boxstyle='round,pad=0.3', fc='#0a0e1f',
                  ec=C_FREGION, alpha=0.85))

# ── Ecuador magnético ─────────────────────────────────────────────────────────
ax.plot([-2.5, 2.5], [0, 0], linestyle='--',
        color=C_EQUATOR, linewidth=1.2, dashes=(6, 4), zorder=4, alpha=0.7)

ax.text(2.55, 0.06, 'Ecuador\nMagnético',
        fontsize=8.5, color=C_EQUATOR)

# ── Burbuja de plasma ─────────────────────────────────────────────────────────
ax.add_patch(Ellipse((0, 1.5), 0.70, 1.05,
                     color=C_BUBBLE, alpha=0.20, zorder=6))
ax.add_patch(Ellipse((0, 1.5), 0.70, 1.05,
                     fill=False, ec=C_BUBBLE,
                     linewidth=2.8, linestyle='--', zorder=7))

ax.text(0, 2.75,
        'Burbuja de Plasma\n(Zona de Depleción)',
        fontsize=10, color=C_BUBBLE,
        ha='center', fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.35',
                  fc='#0a0e1f', ec=C_BUBBLE, alpha=0.90))

# ── Satélite GNSS ─────────────────────────────────────────────────────────────
sat_x, sat_y = -3.2, 4.0
ax.scatter(sat_x, sat_y, s=280, color=C_SAT,
           marker='*', edgecolors='white', zorder=12)

ax.text(sat_x, sat_y+0.6,
        'Satélite GNSS', fontsize=10,
        color=C_SAT, ha='center', fontweight='bold')

# ── Receptor ───────────────────────────────────────────────────────────────────
rx_x, rx_y = 0.35, -1.0
ax.scatter(rx_x, rx_y, s=120, color='#aaffaa', zorder=12)
ax.text(rx_x+0.25, rx_y,
        'Receptor\nen Tierra',
        fontsize=9.5, color='#aaffaa')

# ══════════════════════════════════════════════════════════════════════════════
# ── SEÑAL IDEAL ────────────────────────────────────────────────────────────────
# ══════════════════════════════════════════════════════════════════════════════
ideal_x = np.linspace(sat_x, rx_x, 400)
ideal_y = np.linspace(sat_y, rx_y, 400)

ax.plot(ideal_x, ideal_y,
        color=C_IDEAL, linewidth=2.8,
        linestyle='--', dashes=(9, 5),
        zorder=8)

# ══════════════════════════════════════════════════════════════════════════════
# ── SEÑAL PERTURBADA (quiebre angular fuerte) ─────────────────────────────────
# ══════════════════════════════════════════════════════════════════════════════
bend_x = -0.3
bend_y = 1.9

rx_shifted_x = rx_x + 0.4
rx_shifted_y = rx_y + 0.2

ax.plot([sat_x, bend_x],
        [sat_y, bend_y],
        color=C_REFRACTED, linewidth=3.2, zorder=9)

ax.plot([bend_x, rx_shifted_x],
        [bend_y-0.7, rx_shifted_y],
        color=C_REFRACTED, linewidth=3.2, zorder=9)

# ── Error de posicionamiento ──────────────────────────────────────────────────
ax.annotate('', xy=(rx_shifted_x, rx_shifted_y),
            xytext=(rx_x, rx_y),
            arrowprops=dict(arrowstyle='<->',
                            color='#ffff00', lw=2.2))

ax.text(rx_shifted_x+0.2,
        (rx_shifted_y+rx_y)/2,
        'Error de\nposicionamiento\n(pseudo-rango)',
        fontsize=8.5, color='#ffff00')

# ── Ajustes finales ────────────────────────────────────────────────────────────
ax.set_xlim(-4.5, 4.5)
ax.set_ylim(-2.0, 5.4)
ax.set_aspect('equal')
ax.set_xticks([])
ax.set_yticks([])

plt.tight_layout()

# ── Guardado profesional ───────────────────────────────────────────────────────
output_dir = "outputs"
os.makedirs(output_dir, exist_ok=True)

plt.savefig(os.path.join(output_dir, "plasma_bubble_v3.png"),
            dpi=300, bbox_inches='tight', facecolor='#0a0e1f')

plt.savefig(os.path.join(output_dir, "plasma_bubble_v3.pdf"),
            dpi=600, bbox_inches='tight', facecolor='#0a0e1f')

plt.savefig(os.path.join(output_dir, "plasma_bubble_v3.svg"),
            bbox_inches='tight', facecolor='#0a0e1f')

print("Figura guardada correctamente en carpeta /outputs")

plt.show()