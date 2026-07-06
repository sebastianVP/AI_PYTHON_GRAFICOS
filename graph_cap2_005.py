import matplotlib.pyplot as plt
import matplotlib.patches as patches

# --- 1. CONFIGURACIÓN DE ALTA CALIDAD ---
plt.rcParams['figure.dpi'] = 300  
plt.rcParams['font.family'] = 'sans-serif' 

fig, ax = plt.subplots(figsize=(16, 9))
ax.axis('off')
ax.set_facecolor('#FFFFFF') # Fondo blanco puro para máximo contraste

# --- 2. DEFINICIÓN DE LÍMITES Y COORDENADAS ---
ax.set_xlim(0, 20)
ax.set_ylim(0, 10)

# --- 3. ESTILOS DE FUENTE LIMPIOS ---
font_title = {'weight': 'bold', 'size': 18, 'color': 'black'}
font_caption = {'weight': 'bold', 'size': 14, 'color': '#2C3E50'}
font_math_large = {'style': 'italic', 'weight': 'bold', 'size': 14, 'color': 'black'}
font_labels = {'weight': 'bold', 'size': 12, 'color': '#34495E'}
font_axis = {'weight': 'bold', 'size': 13, 'color': 'black'}

# --- 4. ENCABEZADO PRINCIPAL ---
ax.text(10, 9.0, "Figura 2.5. Proyección temporal del enfoque predictivo Multi-Step Sequence-to-Sequence.", 
        ha='center', va='center', **font_title)
ax.plot([1, 19], [8.5, 8.5], color='#BDC3C7', linewidth=2) 

# --- 5. DIBUJO DE LA MATRIZ DE ENTRADA (X) [70 x 9] ---
x_input_start = 2.0
y_input_start = 4.0
w_input = 5.0
h_input = 3.5

# Caja principal de la matriz X
rect_input = patches.Rectangle((x_input_start, y_input_start), w_input, h_input, 
                               linewidth=2, edgecolor='#2980B9', facecolor='#EBF5FB', zorder=2)
ax.add_patch(rect_input)

# Dibujar "cuadrícula" simulada para dar apariencia de matriz
for i in range(1, 5):
    ax.plot([x_input_start + i*(w_input/5), x_input_start + i*(w_input/5)], [y_input_start, y_input_start + h_input], color='#AED6F1', lw=1, zorder=3)
for i in range(1, 6):
    ax.plot([x_input_start, x_input_start + w_input], [y_input_start + i*(h_input/6), y_input_start + i*(h_input/6)], color='#AED6F1', lw=1, zorder=3)
ax.text(x_input_start + w_input/2, y_input_start + h_input/2, "...", ha='center', va='center', fontsize=24, color='#2980B9', zorder=4)

# Etiquetas de la matriz de entrada
ax.text(x_input_start + w_input/2, y_input_start + h_input + 0.3, "Matriz de Entrada $X$", ha='center', va='bottom', **font_labels)
ax.text(x_input_start + w_input/2, y_input_start - 0.5, r"$70$ pasos de tiempo ($t-70 \rightarrow t$)", ha='center', va='top', **font_labels)
ax.text(x_input_start - 0.2, y_input_start + h_input/2, r"$9$ Características" + "\n(TEC, S4, etc.)", ha='right', va='center', **font_labels)
ax.text(x_input_start + w_input/2, y_input_start + h_input/2 + 0.7, r"$X \in \mathbb{R}^{70 \times 9}$", ha='center', va='center', **font_math_large)

# --- 6. DIBUJO DEL MODELO SEQ2SEQ ---
x_model_start = 8.5
y_model_start = 4.5
w_model = 3.0
h_model = 2.5

# Flecha de entrada al modelo
ax.annotate('', xy=(x_model_start, 5.75), xytext=(x_input_start + w_input + 0.1, 5.75), 
            arrowprops=dict(arrowstyle="->", lw=3, color='#7F8C8D'))

# Caja del modelo (Corregido: sin boxstyle)
rect_model = patches.Rectangle((x_model_start, y_model_start), w_model, h_model, 
                               linewidth=2.5, edgecolor='#27AE60', facecolor='#EAFAF1', zorder=2)
ax.add_patch(rect_model)
ax.text(x_model_start + w_model/2, y_model_start + h_model/2 + 0.3, "MODELO\nSEQ2SEQ\n(LSTM)", ha='center', va='center', weight='bold', size=14, color='#1E8449')
ax.text(x_model_start + w_model/2, y_model_start + h_model/2 - 0.6, r"$f_{\theta}(X) = \hat{Y}$", ha='center', va='center', **font_math_large)

# --- 7. DIBUJO DEL VECTOR DE SALIDA (Y) [10 x 1] ---
x_output_start = 13.0
y_output_start = 5.25
w_output = 4.0
h_output = 1.0 

# Flecha de salida del modelo
ax.annotate('', xy=(x_output_start - 0.1, 5.75), xytext=(x_model_start + w_model, 5.75), 
            arrowprops=dict(arrowstyle="->", lw=3, color='#7F8C8D'))

# Caja del vector de salida
rect_output = patches.Rectangle((x_output_start, y_output_start), w_output, h_output, 
                               linewidth=2, edgecolor='#C0392B', facecolor='#FDEDEC', zorder=2)
ax.add_patch(rect_output)

# Dibujar "cuadrícula" simulada
for i in range(1, 10):
    ax.plot([x_output_start + i*(w_output/10), x_output_start + i*(w_output/10)], [y_output_start, y_output_start + h_output], color='#F1948A', lw=1, zorder=3)

# Etiquetas del vector de salida
ax.text(x_output_start + w_output/2, y_output_start + h_output + 0.3, r"Vector de Pronóstico $\hat{Y}$", ha='center', va='bottom', **font_labels)
ax.text(x_output_start + w_output/2, y_output_start - 0.3, r"$10$ pasos de tiempo ($t+1 \rightarrow t+10$)", ha='center', va='top', **font_labels)
ax.text(x_output_start + w_output + 0.2, y_output_start + h_output/2, r"$1$ Variable" + "\n(Max S4)", ha='left', va='center', **font_labels)
ax.text(x_output_start + w_output/2, y_output_start + h_output/2, r"$\hat{Y} \in \mathbb{R}^{10 \times 1}$", ha='center', va='center', **font_math_large)

# --- 8. EJE DE TIEMPO INFERIOR (TIME AXIS) ---
y_axis = 2.0
ax.annotate('', xy=(19.0, y_axis), xytext=(1.0, y_axis), arrowprops=dict(arrowstyle="->", lw=2, color='black'))

# Marcas de tiempo
ax.plot([2.0, 2.0], [y_axis-0.2, y_axis+0.2], color='black', lw=2)
ax.text(2.0, y_axis-0.4, r"$t-70$", ha='center', va='top', **font_axis)

ax.plot([x_input_start + w_input, x_input_start + w_input], [y_axis-0.2, y_axis+0.2], color='black', lw=2)
ax.text(x_input_start + w_input, y_axis-0.4, r"$t$ (Presente)", ha='center', va='top', **font_axis)

ax.plot([x_output_start + w_output, x_output_start + w_output], [y_axis-0.2, y_axis+0.2], color='black', lw=2)
ax.text(x_output_start + w_output, y_axis-0.4, r"$t+10$", ha='center', va='top', **font_axis)

# --- 9. BLOQUES DE TEXTO INFERIORES ---
ax.text(2.0, 0.5, r"$\bullet$ VENTANA DE OBSERVACIÓN (INPUT): El modelo recibe las variables ionosféricas de las últimas horas.", ha='left', va='bottom', **font_labels)
ax.text(2.0, 0.1, r"$\bullet$ HORIZONTE DE PREDICCIÓN (OUTPUT): El modelo emite directamente la tendencia futura de la inestabilidad.", ha='left', va='bottom', **font_labels)

# --- 10. EXPORTACIÓN ---
plt.tight_layout()
plt.subplots_adjust(bottom=0.05) 
plt.savefig('Figura_2_5_Seq2Seq_MultiStep_Pronostico.pdf', format='pdf', bbox_inches='tight')
plt.savefig('Figura_2_5_Seq2Seq_MultiStep_Pronostico.png', format='png', bbox_inches='tight', dpi=300)

print("¡Imágenes de la Figura 2.5 generadas con éxito! Revisa la carpeta Documents/AI_PYTHON_GRAFICOS")