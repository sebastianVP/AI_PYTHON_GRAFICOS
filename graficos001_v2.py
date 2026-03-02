import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Circle, Ellipse
from matplotlib.lines import Line2D
import matplotlib.patheffects as pe
import matplotlib.gridspec as gridspec
import os

# ══════════════════════════════════════════════════════════════════════════════
# ESTILOS
# ══════════════════════════════════════════════════════════════════════════════
plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'axes.facecolor': '#0a0e1f',
    'figure.facecolor': '#0a0e1f',
    'text.color': 'white',
})

FIG_W, FIG_H = 13.0, 8.0   # ligeramente más ancho para respirar

fig = plt.figure(figsize=(FIG_W, FIG_H))
gs  = gridspec.GridSpec(2, 3,
                        height_ratios=[4.2, 0.90],
                        hspace=0.10, wspace=0.26,
                        left=0.03, right=0.97,
                        top=0.91, bottom=0.06)

ax  = fig.add_subplot(gs[0, :])
ax1 = fig.add_subplot(gs[1, 0])
ax2 = fig.add_subplot(gs[1, 1])
ax3 = fig.add_subplot(gs[1, 2])

for a in [ax, ax1, ax2, ax3]:
    a.set_facecolor('#0a0e1f')

# ── Paleta ─────────────────────────────────────────────────────────────────────
C_EARTH     = '#1a6fbf'
C_IONOS     = '#4da6ff'
C_FREGION   = '#00c8ff'
C_BUBBLE    = '#ff6b35'
C_REFRACTED = '#ff2222'
C_CLEAN2    = '#88ccff'
C_CLEAN3    = '#aaffaa'
C_EQUATOR   = '#aaaaaa'
C_YELLOW    = '#ffff00'

# ── Fuentes ────────────────────────────────────────────────────────────────────
FS_TITLE   = 11.5
FS_LABEL   = 9.5
FS_SMALL   = 8.5
FS_TINY    = 7.5
FS_PANEL   = 8.5
FS_LEGEND  = 8.5

# ══════════════════════════════════════════════════════════════════════════════
# POSICIONES — satélites separados para no cruzarse con etiquetas
# ══════════════════════════════════════════════════════════════════════════════
#   SAT-1 (afectado): izquierda alta          → trayectoria cruza EPB
#   SAT-2 (limpio):   derecha alta            → trayectoria libre
#   SAT-3 (limpio):   derecha media           → trayectoria libre
sats = {
    'SAT-1': {'x': -4.2, 'y': 4.4,  'color': '#ffaa33', 'label': 'PRN-01\n(EPB)'},
    'SAT-2': {'x':  0.2, 'y': 4.6,  'color': C_CLEAN2,  'label': 'PRN-14'},
    'SAT-3': {'x':  4.4, 'y': 3.2,  'color': C_CLEAN3,  'label': 'PRN-22'},
}

rx_x, rx_y  =  0.20, -1.10    # receptor

# Burbuja — sobre la trayectoria SAT-1→receptor, dentro Región F
bub_cx, bub_cy = -1.55,  1.05
bub_a,  bub_b  =  0.52,  0.68

# ── Intersección rayo-elipse ───────────────────────────────────────────────────
def ellipse_intersect(sat, rx, cx, cy, a, b):
    dx, dy = rx[0]-sat[0], rx[1]-sat[1]
    ox, oy = sat[0]-cx,    sat[1]-cy
    A = (dx/a)**2 + (dy/b)**2
    B = 2*((ox*dx)/a**2 + (oy*dy)/b**2)
    C = (ox/a)**2 + (oy/b)**2 - 1
    disc = B**2 - 4*A*C
    if disc < 0:
        return None, None
    sq = np.sqrt(disc)
    return (-B-sq)/(2*A), (-B+sq)/(2*A)

def lerp(p1, p2, t):
    return (p1[0]+t*(p2[0]-p1[0]), p1[1]+t*(p2[1]-p1[1]))

s1 = sats['SAT-1']
t_in, t_out = ellipse_intersect(
    (s1['x'], s1['y']), (rx_x, rx_y),
    bub_cx, bub_cy, bub_a, bub_b)
pt_in  = lerp((s1['x'], s1['y']), (rx_x, rx_y), t_in)
pt_out = lerp((s1['x'], s1['y']), (rx_x, rx_y), t_out)

# ══════════════════════════════════════════════════════════════════════════════
# PANEL ESPACIAL
# ══════════════════════════════════════════════════════════════════════════════

# 1. Estrellas
rng = np.random.default_rng(42)
ax.scatter(rng.uniform(-6,6,160), rng.uniform(-2.5,5.8,160),
           s=rng.uniform(0.3,2.2,160), c='white',
           alpha=rng.uniform(0.12,0.60,160), zorder=0)

# 2. Tierra
ax.add_patch(Circle((0,0), 1.0, color=C_EARTH, zorder=5, linewidth=2, ec='#5ab4ff'))
for r,a in zip(np.linspace(1.0,1.18,10), np.linspace(0.18,0.0,10)):
    ax.add_patch(Circle((0,0), r, color=C_IONOS, alpha=a, zorder=4, linewidth=0))
ax.text(0, 0.0, 'TIERRA', ha='center', va='center',
        fontsize=FS_LABEL, fontweight='bold', color='white', zorder=6)

# 3. Región F — banda anular
theta = np.linspace(0, 2*np.pi, 360)
for r,a in zip([1.25,1.40,1.55,1.70,1.75],[0.13,0.10,0.07,0.04,0.0]):
    ax.fill(r*np.cos(theta), r*np.sin(theta), color=C_FREGION, alpha=a, zorder=2)
ax.add_patch(Circle((0,0),1.75,fill=False,ec=C_FREGION,linestyle='--',linewidth=1.5,zorder=3))
ax.add_patch(Circle((0,0),1.25,fill=False,ec=C_FREGION,linestyle=':',linewidth=1.2,zorder=3))
# Etiqueta Región F — esquina superior derecha, lejos de trayectorias
ax.text(3.30, 3.30, 'Región F\n(~300–600 km)',
        fontsize=FS_SMALL, color=C_FREGION, ha='center', va='center', zorder=10,
        bbox=dict(boxstyle='round,pad=0.30', fc='#0a0e1f', ec=C_FREGION, alpha=0.90))
# flecha desde etiqueta al borde exterior de Región F
ax.annotate('', xy=(1.75*np.cos(np.radians(48)), 1.75*np.sin(np.radians(48))),
            xytext=(2.72, 3.05),
            arrowprops=dict(arrowstyle='->', color=C_FREGION, lw=0.9), zorder=9)

# 4. Ecuador magnético — línea horizontal
ax.plot([-5.2, 5.2], [0,0], linestyle='--', color=C_EQUATOR,
        linewidth=1.2, dashes=(6,4), zorder=4, alpha=0.70)
# Etiqueta ecuador — extremo izquierdo, no interfiere con señales
ax.text(-5.15, 0.18, 'Ecuador\nMagnético',
        fontsize=FS_SMALL, color=C_EQUATOR, va='bottom', ha='left', alpha=0.85)

# 5. Burbuja de plasma — izquierda del centro
ax.add_patch(Ellipse((bub_cx,bub_cy), 2*bub_a, 2*bub_b,
                     color=C_BUBBLE, alpha=0.18, zorder=6))
ax.add_patch(Ellipse((bub_cx,bub_cy), 2*bub_a, 2*bub_b,
                     fill=False, ec=C_BUBBLE, linewidth=2.6,
                     linestyle='--', zorder=7))
for s,a in zip([0.85,0.65,0.44,0.24],[0.05,0.07,0.11,0.15]):
    ax.add_patch(Ellipse((bub_cx,bub_cy), 2*bub_a*s, 2*bub_b*s,
                         color=C_BUBBLE, alpha=a, zorder=7))
# Etiqueta burbuja — ENCIMA de la burbuja, zona despejada
ax.text(bub_cx, bub_cy + bub_b + 0.50,
        'Burbuja de Plasma (EPB)\n∇Ne depleción',
        fontsize=FS_SMALL, color=C_BUBBLE, ha='center', va='bottom',
        fontweight='bold', zorder=11,
        bbox=dict(boxstyle='round,pad=0.30', fc='#0a0e1f',
                  ec=C_BUBBLE, alpha=0.93, linewidth=1.2))

# 6. Satélites
def draw_satellite(ax, x, y, label, color):
    # cuerpo
    ax.scatter(x, y, s=200, color=color, zorder=12,
               marker='*', edgecolors='white', linewidths=0.4)
    # paneles solares
    for dy in [-0.19, 0.19]:
        ax.plot([x-0.40, x+0.40], [y+dy]*2,
                color=color, linewidth=3.2, solid_capstyle='round', zorder=11)
        ax.plot([x-0.40, x+0.40], [y+dy]*2,
                color='#0a0e1f', linewidth=1.4, solid_capstyle='round', zorder=12)
    ax.text(x, y+0.50, label, fontsize=FS_SMALL, color=color,
            ha='center', fontweight='bold', zorder=12,
            bbox=dict(boxstyle='round,pad=0.24', fc='#0a0e1f',
                      ec=color, alpha=0.93))

for k,s in sats.items():
    draw_satellite(ax, s['x'], s['y'], s['label'], s['color'])

# 7. Receptor — único punto, centro-bajo
ax.scatter(rx_x, rx_y, s=140, color='white', zorder=13,
           marker='^', edgecolors='#4da6ff', linewidths=1.4)
ax.plot([rx_x, rx_x], [rx_y-0.02, rx_y-0.22],
        color='white', linewidth=2.6, zorder=13)
ax.plot([rx_x-0.19, rx_x+0.19], [rx_y-0.22]*2,
        color='white', linewidth=2.6, zorder=13)
# Etiqueta receptor — a la derecha, sin solaparse
ax.text(rx_x+0.32, rx_y+0.10,
        'Receptor GNSS\n(punto único)',
        fontsize=FS_SMALL, color='white', va='center', ha='left',
        bbox=dict(boxstyle='round,pad=0.26', fc='#0a0e1f',
                  ec='white', alpha=0.92))

# ══════════════════════════════════════════════════════════════════════════════
# TRAYECTORIAS
# ══════════════════════════════════════════════════════════════════════════════
halo_w  = [pe.Stroke(linewidth=5.5, foreground='#1a1a3a', alpha=0.55), pe.Normal()]
halo_r  = [pe.Stroke(linewidth=5.5, foreground='#2a0000', alpha=0.65), pe.Normal()]
halo_c2 = [pe.Stroke(linewidth=4.5, foreground='#00112a', alpha=0.50), pe.Normal()]
halo_c3 = [pe.Stroke(linewidth=4.5, foreground='#001a0a', alpha=0.50), pe.Normal()]

# ── PRN-14 y PRN-22 — líneas limpias ─────────────────────────────────────────
for key, halo in [('SAT-2', halo_c2), ('SAT-3', halo_c3)]:
    s = sats[key]
    ax.plot([s['x'], rx_x], [s['y'], rx_y],
            color=s['color'], linewidth=2.0, zorder=8, path_effects=halo)
    # flecha en el 60% del recorrido
    fx = s['x'] + 0.60*(rx_x - s['x'])
    fy = s['y'] + 0.60*(rx_y - s['y'])
    ax.annotate('', xy=(fx, fy),
                xytext=(fx - 0.01*(rx_x-s['x']),
                        fy - 0.01*(rx_y-s['y'])),
                arrowprops=dict(arrowstyle='->', color=s['color'], lw=1.8), zorder=9)

# ── PRN-01 tramo compartido (blanco) — sat → entrada burbuja ─────────────────
ax.plot([s1['x'], pt_in[0]], [s1['y'], pt_in[1]],
        color='white', linewidth=2.6, zorder=9, solid_capstyle='round',
        path_effects=halo_w)
# mini-etiqueta centrada en el tramo compartido
mid_wx = (s1['x'] + pt_in[0]) / 2
mid_wy = (s1['y'] + pt_in[1]) / 2
ax.text(mid_wx - 0.55, mid_wy + 0.30, 'Tramo común',
        fontsize=FS_TINY, color='white', ha='center', style='italic',
        bbox=dict(boxstyle='round,pad=0.18', fc='#0a0e1f',
                  ec='white', alpha=0.75, linewidth=0.7))

# ── PRN-01 dentro EPB — curva roja ────────────────────────────────────────────
t_b  = np.linspace(0, 1, 120)
bxi  = pt_in[0]*(1-t_b) + pt_out[0]*t_b
byi  = pt_in[1]*(1-t_b) + pt_out[1]*t_b
dx_r = pt_out[0]-pt_in[0]; dy_r = pt_out[1]-pt_in[1]
ln   = np.sqrt(dx_r**2 + dy_r**2)
px, py = dy_r/ln, -dx_r/ln
bx_p = bxi + 0.40*np.sin(np.pi*t_b)*px
by_p = byi + 0.40*np.sin(np.pi*t_b)*py
ax.plot(bx_p, by_p, color=C_REFRACTED, linewidth=2.8, zorder=10, path_effects=halo_r)

# ── PRN-01 salida EPB → receptor (mismo punto) ───────────────────────────────
exit_px, exit_py = bx_p[-1], by_p[-1]
ax.plot([exit_px, rx_x], [exit_py, rx_y],
        color=C_REFRACTED, linewidth=2.8, zorder=10, path_effects=halo_r)
# flecha final
frac = 0.68
ax.annotate('', xy=(rx_x, rx_y),
            xytext=(exit_px + frac*(rx_x-exit_px),
                    exit_py + frac*(rx_y-exit_py)),
            arrowprops=dict(arrowstyle='->', color=C_REFRACTED, lw=2.1), zorder=11)

# ── Nota refracción — junto al punto de entrada, sin solaparse ───────────────
ax.text(pt_in[0] - 0.80, pt_in[1] + 0.55,
        'Refracción\n(Δn ≠ 0)',
        fontsize=FS_TINY, color='#ffaa00', ha='center',
        bbox=dict(boxstyle='round,pad=0.20', fc='#0a0e1f',
                  ec='#ffaa00', alpha=0.88))
ax.annotate('', xy=(pt_in[0]-0.02, pt_in[1]+0.02),
            xytext=(pt_in[0]-0.72, pt_in[1]+0.44),
            arrowprops=dict(arrowstyle='->', color='#ffaa00', lw=1.0), zorder=11)

# ── Aviso receptor — DEBAJO del receptor, centrado ───────────────────────────
ax.text(rx_x, rx_y - 0.55,
        '⚠  Misma posición geográfica\n     Amplitud (S4) y fase (σφ) alteradas',
        fontsize=FS_SMALL, color=C_YELLOW, ha='center', va='top',
        bbox=dict(boxstyle='round,pad=0.26', fc='#1a1000',
                  ec=C_YELLOW, alpha=0.95, linewidth=1.2))

# ── Etiquetas de trayectorias — zona izquierda libre ─────────────────────────
# PRN-01 afectado: entre satélite y burbuja, lado izquierdo
ax.text(-5.10, 1.80,
        'PRN-01\nSeñal afectada (EPB)',
        fontsize=FS_LABEL, color=C_REFRACTED, ha='left', va='center',
        fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.30', fc='#0a0e1f',
                  ec=C_REFRACTED, alpha=0.93, linewidth=1.1))
ax.annotate('', xy=(-2.60, 1.40), xytext=(-4.60, 1.80),
            arrowprops=dict(arrowstyle='->', color=C_REFRACTED, lw=1.0,
                            connectionstyle='arc3,rad=0.15'), zorder=9)

# PRN-14 / PRN-22 limpias: zona derecha, entre los dos satélites
ax.text(3.80, 2.80,
        'PRN-14 / PRN-22\nSeñales limpias',
        fontsize=FS_LABEL, color=C_CLEAN2, ha='center', va='center',
        bbox=dict(boxstyle='round,pad=0.30', fc='#0a0e1f',
                  ec=C_CLEAN2, alpha=0.92, linewidth=1.1))
# flecha apunta a la zona media entre las dos trayectorias limpias
ax.annotate('', xy=(1.50, 1.60), xytext=(3.30, 2.68),
            arrowprops=dict(arrowstyle='->', color=C_CLEAN2, lw=1.0,
                            connectionstyle='arc3,rad=-0.18'), zorder=9)

# Ajustes panel espacial
ax.set_xlim(-5.5, 5.5)
ax.set_ylim(-2.2, 5.8)
ax.set_aspect('equal')
ax.set_xticks([]); ax.set_yticks([])
for sp in ax.spines.values():
    sp.set_edgecolor('#4da6ff'); sp.set_linewidth(0.8)

# ══════════════════════════════════════════════════════════════════════════════
# LEYENDA — esquina inferior izquierda, compacta
# ══════════════════════════════════════════════════════════════════════════════
legend_elements = [
    Line2D([0],[0], color='white',       lw=2.2,
           label='Tramo libre de EPB (señal no perturbada)'),
    Line2D([0],[0], color=C_REFRACTED,   lw=2.2,
           label='PRN-01 — señal afectada (S4 ↑, σφ ↑)'),
    Line2D([0],[0], color=C_CLEAN2,      lw=1.8,
           label='PRN-14 — señal limpia'),
    Line2D([0],[0], color=C_CLEAN3,      lw=1.8,
           label='PRN-22 — señal limpia'),
    mpatches.Patch(fc=C_BUBBLE,  alpha=0.45, ec=C_BUBBLE,  lw=1.3, ls='--',
                   label='Burbuja de plasma (EPB)'),
    mpatches.Patch(fc=C_FREGION, alpha=0.22, ec=C_FREGION, lw=1.1, ls='--',
                   label='Región F ionosférica'),
]
leg = ax.legend(handles=legend_elements,
                loc='lower left',
                bbox_to_anchor=(0.0, 0.0),
                fontsize=FS_LEGEND, framealpha=0.96,
                facecolor='#111628', edgecolor='#4da6ff',
                labelcolor='white', handlelength=2.2,
                borderpad=0.6, labelspacing=0.4,
                title='LEYENDA', title_fontsize=FS_LEGEND+0.5)
leg.get_title().set_color('#4da6ff')
leg.get_title().set_fontweight('bold')

# ══════════════════════════════════════════════════════════════════════════════
# PANELES DE SEÑAL
# ══════════════════════════════════════════════════════════════════════════════
t_sig = np.linspace(0, 4*np.pi, 500)

def signal_panel(ax_s, t, signal, color, title, subtitle,
                 show_ref=True, ref_color='#445566'):
    ax_s.set_facecolor('#060a18')
    if show_ref:
        ax_s.plot(t, np.sin(t), color=ref_color, linewidth=1.3,
                  linestyle='--', alpha=0.55)
    ax_s.plot(t, signal, color=color, linewidth=1.8,
              path_effects=[pe.Stroke(linewidth=3.2, foreground=color, alpha=0.20),
                             pe.Normal()])
    ax_s.axhline(0, color='#334455', linewidth=0.7, zorder=0)
    ax_s.set_xlim(t[0], t[-1])
    ax_s.set_ylim(-2.3, 2.3)
    ax_s.set_xticks([]); ax_s.set_yticks([])
    for sp in ax_s.spines.values():
        sp.set_edgecolor(color); sp.set_linewidth(1.2)
    ax_s.set_title(title, fontsize=FS_PANEL, color=color,
                   fontweight='bold', pad=4)
    ax_s.text(0.97, 0.95, subtitle,
              transform=ax_s.transAxes, fontsize=6.8,
              color=color, ha='right', va='top',
              bbox=dict(boxstyle='round,pad=0.18', fc='#060a18',
                        ec=color, alpha=0.85))

# Señal EPB
env = 1.0 + 0.75*np.sin(0.55*t_sig+0.5) \
          - 0.50*np.cos(1.10*t_sig+1.2) \
          + 0.25*np.sin(2.20*t_sig)
env = np.clip(env, 0.05, 2.0)
phase_noise = (0.60*np.sin(0.80*t_sig+0.3)
             + 0.35*np.sin(1.90*t_sig+2.1)
             + 0.20*np.sin(3.50*t_sig))
sig_epb = env * np.sin(t_sig + phase_noise)

signal_panel(ax1, t_sig, sig_epb,
             color=C_REFRACTED,
             title='PRN-01 — Afectado por EPB',
             subtitle='S4 ↑  /  σφ ↑\nAmplitud y fase perturbadas',
             show_ref=True)
ax1.annotate('Amp.\nfluctuante',
             xy=(t_sig[100], sig_epb[100]),
             xytext=(t_sig[100]-1.8, 1.95),
             fontsize=6.5, color='#ffaa00',
             arrowprops=dict(arrowstyle='->', color='#ffaa00', lw=0.8))
ax1.annotate('Desfase\nfase',
             xy=(t_sig[320], sig_epb[320]),
             xytext=(t_sig[320]+0.6, -1.95),
             fontsize=6.5, color='#ffdd88',
             arrowprops=dict(arrowstyle='->', color='#ffdd88', lw=0.8))

signal_panel(ax2, t_sig, np.sin(t_sig),
             color=C_CLEAN2,
             title='PRN-14 — Sin perturbación',
             subtitle='S4 ≈ 0  /  σφ ≈ 0\nAmplitud y fase estables',
             show_ref=False)
ax2.text(0.50, 0.08, 'Amplitud constante · Fase coherente',
         transform=ax2.transAxes, fontsize=6.8,
         color=C_CLEAN2, ha='center', va='bottom',
         bbox=dict(boxstyle='round,pad=0.18', fc='#060a18',
                   ec=C_CLEAN2, alpha=0.80))

signal_panel(ax3, t_sig, np.sin(t_sig+0.35),
             color=C_CLEAN3,
             title='PRN-22 — Sin perturbación',
             subtitle='S4 ≈ 0  /  σφ ≈ 0\nAmplitud y fase estables',
             show_ref=False)
ax3.text(0.50, 0.08, 'Amplitud constante · Fase coherente',
         transform=ax3.transAxes, fontsize=6.8,
         color=C_CLEAN3, ha='center', va='bottom',
         bbox=dict(boxstyle='round,pad=0.18', fc='#060a18',
                   ec=C_CLEAN3, alpha=0.80))

# Pie de figura
fig.text(0.50, 0.005,
         'Señales recibidas en el mismo receptor  |  '
         'La EPB modifica amplitud (S4) y fase (σφ), no la posición geográfica de llegada',
         ha='center', va='bottom', fontsize=7.5,
         color='#aaccff', style='italic')

# ══════════════════════════════════════════════════════════════════════════════
# TÍTULO
# ══════════════════════════════════════════════════════════════════════════════
fig.suptitle(
    'Cintilación Ionosférica GNSS por Burbuja de Plasma Ecuatorial (EPB)\n'
    'La señal llega al mismo receptor — amplitud (S4) y fase (σφ) perturbadas',
    fontsize=FS_TITLE, fontweight='bold', color='white', y=0.985,
    bbox=dict(boxstyle='round,pad=0.42', fc='#111628', ec='#4da6ff', alpha=0.93))

# ══════════════════════════════════════════════════════════════════════════════
# GUARDADO
# ══════════════════════════════════════════════════════════════════════════════
output_dir = r"outputs"
os.makedirs(output_dir, exist_ok=True)

for fname, kw in [
    ("plasma_bubble_clean.png", dict(dpi=300)),
    ("plasma_bubble_clean.pdf", dict(dpi=600)),
    ("plasma_bubble_clean.svg", dict()),
]:
    plt.savefig(os.path.join(output_dir, fname),
                bbox_inches='tight', facecolor='#0a0e1f', **kw)

print("¡Guardado en:", output_dir)
plt.show()
