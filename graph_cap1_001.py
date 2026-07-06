import matplotlib.pyplot as plt

# --- CONFIGURACIÓN DE ALTA CALIDAD ---
plt.rcParams['figure.dpi'] = 300  # Nivel de DPI para la visualización local
fig, ax = plt.subplots(figsize=(18, 9))  # Lienzo extra grande para que respiren los textos
ax.axis('off')

# --- PALETA DE COLORES ACADÉMICOS (PROFESIONAL) ---
COLOR_ESPINA = '#1C2833'    # Gris/Azul muy oscuro para la estructura principal
COLOR_CABEZA = '#922B21'    # Rojo óxido sobrio para el problema central
COLOR_CATEGORIA = '#21618C' # Azul oscuro profesional para categorías
COLOR_TEXTO = '#17202A'     # Casi negro para el texto de las causas
COLOR_FONDO_CAUSA = '#F4F6F7' # Gris muy claro para el fondo de las causas
COLOR_CONECTOR = '#7F8C8D' # Gris para las líneas conectoras sólidas

# --- 1. DEFINICIÓN EXPLICITA DE LOS LÍMITES DEL LIENZO ---
ax.set_xlim(0, 13)
ax.set_ylim(0, 10)
Main_Y = 5 # Altura de la espina central

# --- 2. ESPINA CENTRAL (Flecha principal impecable) ---
ax.annotate('', xy=(10.5, Main_Y), xytext=(1, Main_Y),
            arrowprops=dict(arrowstyle="wedge,tail_width=0.4", color=COLOR_ESPINA, lw=2, zorder=1))

# --- 3. CABEZA DEL PESCADO (El Problema Central - Fuente Grande) ---
efecto_texto = "Vulnerabilidad y\nDegradación de\nSeñales GNSS sobre el Perú"
ax.text(10.7, Main_Y, efecto_texto, fontsize=18, fontweight='bold', color='white',
        bbox=dict(facecolor=COLOR_CABEZA, edgecolor='#641E16', boxstyle='round,pad=1.1', linewidth=2.5, zorder=10),
        ha='left', va='center')

# --- 4. CATEGORÍAS Y CAUSAS DETALLADAS ---
categorias = [
    # (X_origen_en_espina, Direccion_Y, Título, [Causas])
    (4.5, 1, 'Fenómenos Físicos\n(Ionosfera)', 
     ['Inestabilidad Rayleigh-Taylor (RTI)', 'Anomalía Ecuatorial (EIA)', 'Pico del Ciclo Solar 25']),
    
    (9.0, 1, 'Factores Instrumentales\n(Ruido)', 
     ['Ruido Multipath (Elevación < 30°)', 'Pérdida de enganche (Loss of Lock)', 'Ruido térmico del receptor']),
    
    (4.5, -1, 'Limitaciones Algorítmicas\n(IA/ML)', 
     ['Uso tradicional del error MSE', 'Desbalance extremo de clases (0.28%)', 'Modelos lineales/parsimoniosos (Simples)']),
    
    (9.0, -1, 'Exigencias Operativas\n(SAT)', 
     ['Necesidad de predicción en < 10 min', 'Latencia de procesamiento', 'Falsas alarmas'])
]

# --- 5. BUCLE ROBUSTO PARA ESPINAS Y CAUSAS ---
for x_origen, direccion, titulo, causas in categorias:
    y_origen = Main_Y
    y_extremo = Main_Y + direccion * 3.7
    x_extremo = x_origen - 2.8  # Inclinación suave y controlada
    
    # --- 5a. Espina diagonal (Categoría) ---
    ax.annotate('', xy=(x_origen, y_origen), xytext=(x_extremo, y_extremo),
                arrowprops=dict(arrowstyle="->", color=COLOR_CATEGORIA, lw=3.5, zorder=2))
    
    # --- 5b. Título de la Categoría (Fuente Grande en Cajas) ---
    ax.text(x_extremo, y_extremo + (direccion * 0.5), titulo, fontsize=15, fontweight='bold',
            color='white', ha='center', va='center',
            bbox=dict(facecolor=COLOR_CATEGORIA, edgecolor='#1A5276', boxstyle='round,pad=0.6', linewidth=2, zorder=10))
    
    # --- 5c. Procesamiento de las causas usando ANNOTATE (Impecable) ---
    for i, causa in enumerate(causas):
        # Distribución matemática en la línea diagonal
        fraccion = (i + 1) / (len(causas) + 1.1) 
        x_causa_on_line = x_extremo + fraccion * (x_origen - x_extremo)
        y_causa_on_line = y_extremo - fraccion * (y_extremo - y_origen)
        
        # Orientación dinámica: arriba derecha, abajo izquierda
        ha_align = 'right' if direccion == 1 else 'left'
        offset_x = -0.3 if direccion == 1 else 0.3
        
        # --- EL CAMBIO CLAVE: Usar annotate() garantiza la conexión ---
        ax.annotate(causa,
                    xy=(x_causa_on_line, y_causa_on_line), # Punto de origen en la espina diagonal
                    xytext=(x_causa_on_line + offset_x, y_causa_on_line), # Punto del texto
                    ha=ha_align, va='center', # Alineaciones
                    fontsize=13, fontweight='medium', color=COLOR_TEXTO, # Estilos de texto
                    # Caja de fondo de la causa
                    bbox=dict(facecolor=COLOR_FONDO_CAUSA, edgecolor='#BDC3C7', boxstyle='round,pad=0.5', alpha=0.98, zorder=4),
                    # Propiedades de la línea conectoras (SÓLIDA)
                    arrowprops=dict(arrowstyle="-", color=COLOR_CONECTOR, lw=1.5, zorder=3)
                   )

# --- 6. TÍTULO FORMAL INFERIOR ---
# Colocado con coordenadas explícitas y margen seguro para que no se corte
fig.text(0.5, 0.05, 'Figura 1.1. Diagrama de Ishikawa de las causas y efectos del centelleo ionosférico en señales GNSS sobre el Perú.', 
         ha='center', fontsize=16, fontweight='bold', color='black')

# --- 7. EXPORTACIÓN IMPECABLE (ALTA RESOLUCIÓN Y MARGENES SEGUROS) ---
# plt.tight_layout() # Comentado, a veces causa problemas si no se controlan los límites
plt.subplots_adjust(bottom=0.12) # Espacio extra explícito para el título inferior
plt.savefig('Figura_1_1_Ishikawa_Impecable.pdf', format='pdf', bbox_inches=None) # bbox_inches=None garantiza que use los limites definidos
plt.savefig('Figura_1_1_Ishikawa_Impecable.png', format='png', bbox_inches=None, dpi=300)

plt.show()