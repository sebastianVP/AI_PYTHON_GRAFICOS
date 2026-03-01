import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch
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

# ── Layout: panel principal (arriba) + 3 paneles de señal (abajo) ──────────────
fig = plt.figure(figsize=(16, 13))
gs  = gridspec.GridSpec(2, 3,
                        height_ratios=[2.6, 1.0],
                        hspace=0.06, wspace=0.28,
                        left=0.04, right=0.97,
                        top=0.93, bottom=0.04)

ax   = fig.add_subplot(gs[0, :])          # panel espacial (fila 0, todas las columnas)
ax1  = fig.add_subplot(gs[1, 0])          # señal PRN-01 afectada
ax2  = fig.add_subplot(gs[1, 1])          # señal PRN-14 limpia
ax3  = fig.add_subplot(gs[1, 2])          # señal PRN-22 limpia

for a in [ax, ax1, ax2, ax3]:
    a.set_facecolor('#0a0e1f')

# ── Paleta ─────────────────────────────────────────────────────────────────────
C_EARTH     = '#1a6fbf'
C_IONOS     = '#4da6ff'
C_FREGION   = '#00c8ff'
C_BUBBLE    = '#ff6b35'
C_REFRACTED = '#ff2222'   # PRN-01 afectado
C_CLEAN2    = '#88ccff'   # PRN-14
C_CLEAN3    = '#aaffaa'   # PRN-22
C_EQUATOR   = '#aaaaaa'
C_YELLOW    = '#ffff00'

# ══════════════════════════════════════════════════════════════════════════════
# POSICIONES
# ══════════════════════════════════════════════════════════════════════════════
sats = {
    'SAT-1': {'x': -3.5, 'y': 4.0, 'color': '#ffaa33', 'label': 'PRN-01\n(EPB)'},
    'SAT-2': {'x':  0.2, 'y': 4.7, 'color': C_CLEAN2,  'label': 'PRN-14'},
    'SAT-3': {'x':  3.6, 'y': 3.7, 'color': C_CLEAN3,  'label': 'PRN-22'},
}

# UN SOLO receptor — todas las señales llegan aquí
rx_x, rx_y = 0.15, -1.05

# Burbuja de plasma
bub_cx, bub_cy = -1.18, 0.96
bub_a,  bub_b  =  0.54, 0.70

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
# ─────────────────  PANEL ESPACIAL  ──────────────────────────────────────────
# ══════════════════════════════════════════════════════════════════════════════

# 1. Fondo estrellado
rng = np.random.default_rng(42)
ax.scatter(rng.uniform(-6,6,160), rng.uniform(-2.5,5.8,160),
           s=rng.uniform(0.5,3.5,160), c='white',
           alpha=rng.uniform(0.15,0.65,160), zorder=0)

# 2. Tierra
ax.add_patch(Circle((0,0), 1.0, color=C_EARTH, zorder=5, linewidth=2, ec='#5ab4ff'))
for r,a in zip(np.linspace(1.0,1.18,10), np.linspace(0.20,0.0,10)):
    ax.add_patch(Circle((0,0), r, color=C_IONOS, alpha=a, zorder=4, linewidth=0))
ax.text(0,-0.05,'TIERRA', ha='center', va='center',
        fontsize=13, fontweight='bold', color='white', zorder=6)

# 3. Región F
theta = np.linspace(0, 2*np.pi, 360)
for r,a in zip([1.25,1.40,1.55,1.70,1.75],[0.14,0.11,0.08,0.05,0.0]):
    ax.fill(r*np.cos(theta), r*np.sin(theta), color=C_FREGION, alpha=a, zorder=2)
ax.add_patch(Circle((0,0),1.75,fill=False,ec=C_FREGION,linestyle='--',linewidth=1.6,zorder=3))
ax.add_patch(Circle((0,0),1.25,fill=False,ec=C_FREGION,linestyle=':',linewidth=1.3,zorder=3))
ax.text(2.10,1.95,'Región F\n(~300–600 km)',fontsize=9,color=C_FREGION,
        ha='center',va='center',zorder=10,
        bbox=dict(boxstyle='round,pad=0.3',fc='#0a0e1f',ec=C_FREGION,alpha=0.88))

# 4. Ecuador magnético
ax.plot([-4.5,4.5],[0,0],linestyle='--',color=C_EQUATOR,
        linewidth=1.3,dashes=(6,4),zorder=4,alpha=0.75)
ax.text(4.55,0.07,'Ecuador\nMagnético',fontsize=8.5,color=C_EQUATOR,va='bottom')

# 5. Burbuja de plasma
ax.add_patch(Ellipse((bub_cx,bub_cy),2*bub_a,2*bub_b,
                     color=C_BUBBLE,alpha=0.20,zorder=6))
ax.add_patch(Ellipse((bub_cx,bub_cy),2*bub_a,2*bub_b,
                     fill=False,ec=C_BUBBLE,linewidth=2.8,linestyle='--',zorder=7))
for s,a in zip([0.85,0.65,0.44,0.24],[0.05,0.08,0.12,0.16]):
    ax.add_patch(Ellipse((bub_cx,bub_cy),2*bub_a*s,2*bub_b*s,
                         color=C_BUBBLE,alpha=a,zorder=7))
ax.text(bub_cx-1.15, bub_cy+0.10,
        'Burbuja de\nPlasma (EPB)\n∇Ne depleción',
        fontsize=9,color=C_BUBBLE,ha='center',va='center',
        fontweight='bold',zorder=11,
        bbox=dict(boxstyle='round,pad=0.35',fc='#0a0e1f',ec=C_BUBBLE,alpha=0.93))
ax.annotate('',xy=(bub_cx-bub_a-0.04,bub_cy),xytext=(bub_cx-1.58,bub_cy),
            arrowprops=dict(arrowstyle='->',color=C_BUBBLE,lw=1.2),zorder=10)

# 6. Satélites
def draw_satellite(ax, x, y, label, color):
    ax.scatter(x,y,s=280,color=color,zorder=12,marker='*',
               edgecolors='white',linewidths=0.5)
    for dy in [-0.22,0.22]:
        ax.plot([x-0.46,x+0.46],[y+dy]*2,color=color,
                linewidth=3.8,solid_capstyle='round',zorder=11)
        ax.plot([x-0.46,x+0.46],[y+dy]*2,color='#0a0e1f',
                linewidth=1.6,solid_capstyle='round',zorder=12)
    ax.text(x,y+0.58,label,fontsize=9,color=color,ha='center',
            fontweight='bold',zorder=12,
            bbox=dict(boxstyle='round,pad=0.28',fc='#0a0e1f',ec=color,alpha=0.93))

for k,s in sats.items():
    draw_satellite(ax, s['x'], s['y'], s['label'], s['color'])

# 7. Receptor (único punto)
ax.scatter(rx_x, rx_y, s=180, color='white', zorder=13,
           marker='^', edgecolors='#4da6ff', linewidths=1.5)
ax.add_patch(plt.Polygon([[rx_x,rx_y+0.24],[rx_x-0.17,rx_y-0.02],[rx_x+0.17,rx_y-0.02]],
                          color='white', alpha=0.0, zorder=12))
ax.plot([rx_x,rx_x],[rx_y-0.02,rx_y-0.26],color='white',linewidth=3,zorder=13)
ax.plot([rx_x-0.22,rx_x+0.22],[rx_y-0.26]*2,color='white',linewidth=3,zorder=13)
ax.text(rx_x+0.30, rx_y+0.05,
        'Receptor GNSS\n(mismo punto)',
        fontsize=9.5,color='white',va='center',
        bbox=dict(boxstyle='round,pad=0.3',fc='#0a0e1f',ec='white',alpha=0.90))

# ══════════════════════════════════════════════════════════════════════════════
# 8. TRAYECTORIAS
# ══════════════════════════════════════════════════════════════════════════════
halo_s  = [pe.Stroke(linewidth=5.5,foreground='#222244',alpha=0.55),pe.Normal()]
halo_r  = [pe.Stroke(linewidth=5.5,foreground='#330000',alpha=0.65),pe.Normal()]
halo_c2 = [pe.Stroke(linewidth=5.0,foreground='#001133',alpha=0.50),pe.Normal()]
halo_c3 = [pe.Stroke(linewidth=5.0,foreground='#002211',alpha=0.50),pe.Normal()]

# ── PRN-14 y PRN-22: trayectorias limpias ─────────────────────────────────────
for key, halo in [('SAT-2', halo_c2), ('SAT-3', halo_c3)]:
    s = sats[key]
    ax.plot([s['x'], rx_x],[s['y'], rx_y],
            color=s['color'], linewidth=2.2, linestyle='-',
            zorder=8, path_effects=halo)
    ax.annotate('',xy=(rx_x,rx_y),
                xytext=(s['x']+0.55*(rx_x-s['x']),
                        s['y']+0.55*(rx_y-s['y'])),
                arrowprops=dict(arrowstyle='->',color=s['color'],lw=2.0),zorder=9)

# ── PRN-01: tramo compartido (blanco) ─────────────────────────────────────────
ax.plot([s1['x'],pt_in[0]],[s1['y'],pt_in[1]],
        color='white',linewidth=2.8,zorder=9,solid_capstyle='round',
        path_effects=halo_s)

# ── PRN-01: dentro EPB — señal perturbada (roja, curva) ───────────────────────
t_b  = np.linspace(0,1,120)
bxi  = pt_in[0]*(1-t_b) + pt_out[0]*t_b
byi  = pt_in[1]*(1-t_b) + pt_out[1]*t_b
dx_r = pt_out[0]-pt_in[0]; dy_r = pt_out[1]-pt_in[1]
ln   = np.sqrt(dx_r**2+dy_r**2)
px, py = dy_r/ln, -dx_r/ln
bx_p = bxi + 0.42*np.sin(np.pi*t_b)*px
by_p = byi + 0.42*np.sin(np.pi*t_b)*py

ax.plot(bx_p, by_p, color=C_REFRACTED,linewidth=3.0,zorder=10,path_effects=halo_r)

# ── PRN-01: salida EPB → receptor (señal perturbada, MISMO punto receptor) ────
exit_px, exit_py = bx_p[-1], by_p[-1]
ax.plot([exit_px, rx_x],[exit_py, rx_y],
        color=C_REFRACTED,linewidth=3.0,zorder=10,path_effects=halo_r)
ax.annotate('',xy=(rx_x,rx_y),
            xytext=(exit_px+0.65*(rx_x-exit_px),
                    exit_py+0.65*(rx_y-exit_py)),
            arrowprops=dict(arrowstyle='->',color=C_REFRACTED,lw=2.3),zorder=11)

# Texto aclaratorio sobre el receptor
ax.text(rx_x-0.05, rx_y-0.60,
        '⚠ Misma posición geográfica\n    Amplitud y fase alteradas',
        fontsize=8.5,color=C_YELLOW,ha='center',va='top',style='italic',
        bbox=dict(boxstyle='round,pad=0.28',fc='#1a1000',ec=C_YELLOW,
                  alpha=0.93,linewidth=1.2))

# Etiqueta refracción
ax.annotate('',xy=(pt_in[0]+px*0.28,pt_in[1]+py*0.28),xytext=pt_in,
            arrowprops=dict(arrowstyle='->',color='#ffaa00',lw=1.5,
                            connectionstyle='arc3,rad=0.40'),zorder=11)
ax.text(pt_in[0]-0.62,pt_in[1]-0.32,'Refracción\nΔn ≠ 0',
        fontsize=7.5,color='#ffaa00',ha='center',
        bbox=dict(boxstyle='round,pad=0.20',fc='#0a0e1f',ec='#ffaa00',alpha=0.85))

# Etiquetas de trayectorias
ax.text(-4.45,2.50,'PRN-01 — Señal\nafectada (EPB)',
        fontsize=9,color=C_REFRACTED,ha='left',va='center',fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.35',fc='#0a0e1f',ec=C_REFRACTED,alpha=0.92))
ax.annotate('',xy=(-2.15,1.55),xytext=(-3.90,2.30),
            arrowprops=dict(arrowstyle='->',color=C_REFRACTED,lw=1.1,
                            connectionstyle='arc3,rad=0.20'),zorder=9)

ax.text(3.00,2.50,'PRN-14 / PRN-22\nSeñales limpias',
        fontsize=9,color=C_CLEAN2,ha='center',va='center',
        bbox=dict(boxstyle='round,pad=0.35',fc='#0a0e1f',ec=C_CLEAN2,alpha=0.90))

# Ajustes panel espacial
ax.set_xlim(-5.5,5.5)
ax.set_ylim(-2.0,5.8)
ax.set_aspect('equal')
ax.set_xticks([]); ax.set_yticks([])
for sp in ax.spines.values():
    sp.set_edgecolor('#4da6ff'); sp.set_linewidth(0.8)

# ══════════════════════════════════════════════════════════════════════════════
# ─────────────────  PANELES DE SEÑAL  ────────────────────────────────────────
# ══════════════════════════════════════════════════════════════════════════════

t_sig = np.linspace(0, 4*np.pi, 500)

# ── Función auxiliar para dibujar panel de señal ──────────────────────────────
def signal_panel(ax_s, t, signal, color, title, subtitle,
                 show_ref=True, ref_color='#444466'):
    ax_s.set_facecolor('#060a18')
    # señal de referencia (limpia, en gris)
    if show_ref:
        ref = np.sin(t)
        ax_s.plot(t, ref, color=ref_color, linewidth=1.2,
                  linestyle='--', alpha=0.55, label='Referencia')
    # señal real
    ax_s.plot(t, signal, color=color, linewidth=1.8,
              path_effects=[pe.Stroke(linewidth=3.2,
                                      foreground=color, alpha=0.25),
                             pe.Normal()])
    ax_s.axhline(0, color='#334455', linewidth=0.7, zorder=0)
    ax_s.set_xlim(t[0], t[-1])
    ax_s.set_ylim(-2.2, 2.2)
    ax_s.set_xticks([]); ax_s.set_yticks([])
    for sp in ax_s.spines.values():
        sp.set_edgecolor(color); sp.set_linewidth(1.2)
    ax_s.set_title(title, fontsize=10, color=color,
                   fontweight='bold', pad=4)
    ax_s.text(0.98, 0.95, subtitle,
              transform=ax_s.transAxes,
              fontsize=7.5, color=color, ha='right', va='top',
              bbox=dict(boxstyle='round,pad=0.2', fc='#060a18',
                        ec=color, alpha=0.85))

# ── PRN-01: amplitud fluctuante + desfase de fase ────────────────────────────
# Amplitud modulada (cintilación de amplitud → índice S4)
rng2   = np.random.default_rng(7)
env    = 1.0 + 0.75*np.sin(0.55*t_sig + 0.5) \
             - 0.50*np.cos(1.10*t_sig + 1.2) \
             + 0.25*np.sin(2.20*t_sig)
env    = np.clip(env, 0.05, 2.0)
# Fase perturbada (cintilación de fase → σφ)
phase_noise = (0.60*np.sin(0.80*t_sig + 0.3)
             + 0.35*np.sin(1.90*t_sig + 2.1)
             + 0.20*np.sin(3.50*t_sig))
sig_epb = env * np.sin(t_sig + phase_noise)

signal_panel(ax1, t_sig, sig_epb,
             color=C_REFRACTED,
             title='PRN-01  —  Afectado por EPB',
             subtitle='S4 ↑  /  σφ ↑\n(amplitud y fase perturbadas)',
             show_ref=True)

# Anotaciones en el panel PRN-01
ax1.annotate('Amplitud\nfluctuante',
             xy=(t_sig[120], sig_epb[120]),
             xytext=(t_sig[120]-1.5, 1.80),
             fontsize=7, color='#ffaa00',
             arrowprops=dict(arrowstyle='->', color='#ffaa00', lw=0.9))
ax1.annotate('Desfase\nde fase',
             xy=(t_sig[310], sig_epb[310]),
             xytext=(t_sig[310]+0.4, -1.80),
             fontsize=7, color='#ffdd88',
             arrowprops=dict(arrowstyle='->', color='#ffdd88', lw=0.9))

# ── PRN-14: señal limpia ───────────────────────────────────────────────────────
sig_clean2 = np.sin(t_sig)
signal_panel(ax2, t_sig, sig_clean2,
             color=C_CLEAN2,
             title='PRN-14  —  Sin perturbación',
             subtitle='S4 ≈ 0  /  σφ ≈ 0\n(amplitud y fase estables)',
             show_ref=False)
ax2.text(0.50, 0.12, 'Amplitud constante\nFase coherente',
         transform=ax2.transAxes, fontsize=7.5,
         color=C_CLEAN2, ha='center', va='bottom',
         bbox=dict(boxstyle='round,pad=0.2', fc='#060a18',
                   ec=C_CLEAN2, alpha=0.80))

# ── PRN-22: señal limpia ───────────────────────────────────────────────────────
sig_clean3 = np.sin(t_sig + 0.35)   # pequeño offset de fase (geométrico, no ionosférico)
signal_panel(ax3, t_sig, sig_clean3,
             color=C_CLEAN3,
             title='PRN-22  —  Sin perturbación',
             subtitle='S4 ≈ 0  /  σφ ≈ 0\n(amplitud y fase estables)',
             show_ref=False)
ax3.text(0.50, 0.12, 'Amplitud constante\nFase coherente',
         transform=ax3.transAxes, fontsize=7.5,
         color=C_CLEAN3, ha='center', va='bottom',
         bbox=dict(boxstyle='round,pad=0.2', fc='#060a18',
                   ec=C_CLEAN3, alpha=0.80))

# ── Etiqueta conjunta bajo los 3 paneles ──────────────────────────────────────
fig.text(0.50, 0.01,
         'Señales recibidas en el mismo receptor  |  '
         'La EPB no desvía la trayectoria geométrica — modifica la amplitud (S4) y la fase (σφ) de la portadora',
         ha='center', va='bottom', fontsize=9, color='#aaccff', style='italic')

# ══════════════════════════════════════════════════════════════════════════════
# LEYENDA PRINCIPAL
# ══════════════════════════════════════════════════════════════════════════════
legend_elements = [
    Line2D([0],[0], color='white',       lw=2.5,
           label='Tramo libre de EPB (señal no perturbada)'),
    Line2D([0],[0], color=C_REFRACTED,   lw=2.5,
           label='PRN-01 — señal afectada (amplitude/fase alteradas)'),
    Line2D([0],[0], color=C_CLEAN2,      lw=2.0,
           label='PRN-14 — señal limpia'),
    Line2D([0],[0], color=C_CLEAN3,      lw=2.0,
           label='PRN-22 — señal limpia'),
    mpatches.Patch(fc=C_BUBBLE,  alpha=0.50, ec=C_BUBBLE,  lw=1.5, ls='--',
                   label='Burbuja de plasma (EPB)'),
    mpatches.Patch(fc=C_FREGION, alpha=0.25, ec=C_FREGION, lw=1.2, ls='--',
                   label='Región F ionosférica'),
]
leg = ax.legend(handles=legend_elements, loc='lower left',
                fontsize=8.4, framealpha=0.96,
                facecolor='#111628', edgecolor='#4da6ff',
                labelcolor='white', handlelength=2.5,
                title='LEYENDA', title_fontsize=9.2)
leg.get_title().set_color('#4da6ff')
leg.get_title().set_fontweight('bold')

# ══════════════════════════════════════════════════════════════════════════════
# TÍTULO
# ══════════════════════════════════════════════════════════════════════════════
fig.suptitle(
    'Cintilación Ionosférica GNSS por Burbuja de Plasma Ecuatorial (EPB)\n'
    'La señal llega al mismo receptor — con amplitud (S4) y fase (σφ) perturbadas',
    fontsize=13, fontweight='bold', color='white', y=0.97,
    bbox=dict(boxstyle='round,pad=0.5', fc='#111628', ec='#4da6ff', alpha=0.93))

# ══════════════════════════════════════════════════════════════════════════════
# GUARDADO
# ══════════════════════════════════════════════════════════════════════════════
output_dir = "C:/Users/soporte/Documents/AI_PYTHON_GRAFICOS/outputs"
os.makedirs(output_dir, exist_ok=True)

plt.savefig(os.path.join(output_dir, "plasma_bubble_v3.png"),
            dpi=300, bbox_inches='tight', facecolor='#0a0e1f')

plt.savefig(os.path.join(output_dir, "plasma_bubble_v3.pdf"),
            dpi=600, bbox_inches='tight', facecolor='#0a0e1f')

plt.savefig(os.path.join(output_dir, "plasma_bubble_v3.svg"),
            bbox_inches='tight', facecolor='#0a0e1f')

print("Figura guardada correctamente en carpeta /outputs")

plt.show()