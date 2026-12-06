# Modelo de la carcasa de cartón del prototipo (fuente única de medidas).
# Ejes: x de izquierda a derecha, y de delante hacia atrás, z hacia arriba desde la mesa. mm.
T = 2          # grosor del cartón paja
BZ = 50        # altura de la base (cara superior)
BW, BD = 280, 360          # base: ancho y fondo
PX, PY = BW / 2, 95        # centro del plato (centrado de lado a lado, a 95 del frente)

# Torre
TW, TD, TH = 220, 180, 370         # ancho, fondo, alto
TX0, TY0 = (BW - TW) / 2, 180      # esquina delantera izquierda (x 30..250, y 180..360)
TX1, TY1 = TX0 + TW, TY0 + TD
IX0, IX1, IY0, IY1 = TX0 + T, TX1 - T, TY0 + T, TY1 - T   # caras interiores
TZ = BZ

# Dispensador de cereal de 2 L (medidas ESTIMADAS a partir de las fotos del vendedor:
# 16,7 × 15 × 28,3 cm con su soporte). Verificarlas con el dispensador en la mano.
DX, DY = 120, 270          # eje vertical del recipiente
D_TAPA_R, D_TAPA_H = 80, 12      # tapa Ø160
D_CUERPO_R = 76                  # cuerpo Ø152
D_CUELLO_R = 50                  # cuello y cámara de la rueda Ø100 (lo que sujetaba el aro)
D_HOMBRO = 148                   # de lo alto de la tapa al hombro que se apoya en el aro
D_EJE = 44                       # del hombro al eje de la rueda
D_SALIDA = 68                    # del hombro al fondo de la cámara (salida del pienso)
EZ = TZ + 208                    # cara de arriba del estante (donde apoya el hombro)
EJE_Z = EZ - D_EJE               # altura del eje de la rueda y del motor
SAL_Z = EZ - D_SALIDA            # salida del pienso
TOPE_Z = EZ + D_HOMBRO           # lo alto de la tapa del recipiente
PLACA_X = DX + 80                # cara izquierda de la placa del motor (MDF de 4 mm)

# Cada pieza: id, nombre, grupo, paso de montaje, tipo, geometría, color, desplazamiento de despiece (dx,dy,dz)
P = []
def add(id, nombre, grupo, paso, tipo, geo, color, exp, medidas, cant=1):
    P.append(dict(id=id, nombre=nombre, grupo=grupo, paso=paso, tipo=tipo, geo=geo, color=color, exp=exp, medidas=medidas, cant=cant))

CARTON, CARTON2, MDF = '#b9a88a', '#a8977a', '#c9a46a'
# --- Base ---
add('B1', 'Tapa de la base', 'Base', 2, 'tapa_agujero', dict(x=0, y=0, z=BZ - T, dx=BW, dy=BD, dz=T, cx=PX, cy=PY, r=80, pas=(TX1 + 4, TY1 - 50, 22, 40)), CARTON, (0, 0, 40),
    f'{BW} × {BD} mm, agujero Ø160 y paso de cables 22 × 40 a la derecha de la torre')
add('B2', 'Faldón delantero', 'Base', 2, 'caja', dict(x=0, y=0, z=0, dx=BW, dy=T, dz=BZ - T), CARTON2, (0, -40, 0), f'{BW} × 48 mm (parte del recorte de la base)')
add('B3', 'Faldón trasero', 'Base', 2, 'caja', dict(x=0, y=BD - T, z=0, dx=BW, dy=T, dz=BZ - T), CARTON2, (0, 40, 0), f'{BW} × 48 mm, ventana 160 × 30 y jack')
add('B4', 'Faldón izquierdo', 'Base', 2, 'caja', dict(x=0, y=0, z=0, dx=T, dy=BD, dz=BZ - T), CARTON2, (-40, 0, 0), f'{BD} × 48 mm (parte del recorte de la base)')
add('B5', 'Faldón derecho', 'Base', 2, 'caja', dict(x=BW - T, y=0, z=0, dx=T, dy=BD, dz=BZ - T), CARTON2, (40, 0, 0), f'{BD} × 48 mm (parte del recorte de la base)')
add('B6', 'Fondo de la base', 'Base', 1, 'caja', dict(x=T, y=T, z=0, dx=BW - 2 * T, dy=BD - 2 * T, dz=2 * T), CARTON, (0, 0, -60), f'{BW - 2 * T} × {BD - 2 * T} mm, cartón doble, desmontable con velcro')
# --- Báscula y electrónica (contexto) ---
add('E1', 'Bandeja de electrónica', 'Electrónica', 3, 'caja', dict(x=25, y=215, z=2 * T, dx=230, dy=125, dz=2 * T), CARTON, (0, 30, -30), '230 × 125 mm, cartón doble')
add('E2', 'Protoboard A', 'Electrónica', 3, 'caja', dict(x=31, y=221, z=3 * T + 2, dx=165, dy=55, dz=9), '#f4f1ea', (0, 30, -30), '165 × 55 mm')
add('E3', 'Protoboard B', 'Electrónica', 3, 'caja', dict(x=31, y=281, z=3 * T + 2, dx=165, dy=55, dz=9), '#f4f1ea', (0, 30, -30), '165 × 55 mm')
add('E4', 'Calza de cartón + MDF de la celda', 'Electrónica', 3, 'caja', dict(x=PX - 100, y=55, z=2 * T, dx=200, dy=80, dz=17), MDF, (0, 0, -30), 'MDF 200 × 80 mm sobre calza de ~13 mm')
add('E5', 'Celda de carga', 'Electrónica', 3, 'caja', dict(x=PX - 40, y=88.5, z=26, dx=80, dy=13, dz=13), '#9aa3ad', (0, 0, -15), '80 × 13 × 13 mm')
add('E6', 'Plataforma del plato', 'Electrónica', 3, 'cil', dict(cx=PX, cy=PY, z=BZ - 5, r=78, h=5), CARTON, (0, 0, 25), '2 discos Ø156 mm pegados')
add('E7', 'Plato de cerámica', 'Electrónica', 3, 'plato', dict(cx=PX, cy=PY, z=BZ, r=72, h=50), '#eef0f2', (0, 0, 70), 'Ø144 × 50 mm')
# --- Marco en U ---
MX0 = PX - 91
add('M1', 'Borde delantero del marco', 'Marco', 4, 'caja', dict(x=MX0, y=6, z=BZ, dx=182, dy=T, dz=45), CARTON2, (0, -45, 20), '182 × 45 mm (antena por dentro)')
add('M2', 'Pared izquierda del marco', 'Marco', 4, 'caja', dict(x=MX0, y=6, z=BZ, dx=T, dy=174, dz=80), CARTON2, (-45, 0, 20), '174 × 80 mm')
add('M3', 'Pared derecha del marco', 'Marco', 4, 'caja', dict(x=MX0 + 182 - T, y=6, z=BZ, dx=T, dy=174, dz=80), CARTON2, (45, 0, 20), '174 × 80 mm')
add('M4', 'Antena del lector', 'Marco', 4, 'caja', dict(x=PX - 22.5, y=8, z=BZ + 8, dx=45, dy=1.5, dz=30), '#7a6a58', (0, -45, 20), 'bobina ~45 × 30 mm')
# --- Torre ---
add('T1', 'Pared delantera de la torre', 'Torre', 5, 'pared_ranura', dict(x=TX0, y=TY0, z=TZ, dx=TW, dy=T, dz=TH, hx=PX - 82, hz=50, hw=164, hh=30), CARTON, (0, -70, 0), f'{TW} × {TH} mm, hueco 164 × 30 a ras del plato')
add('T2', 'Pared trasera (puerta)', 'Torre', 5, 'caja', dict(x=TX0, y=TY1 - T, z=TZ, dx=TW, dy=T, dz=TH), CARTON, (0, 70, 0), f'{TW} × {TH} mm, puerta 170 × 300')
add('T3', 'Pared izquierda de la torre', 'Torre', 5, 'caja', dict(x=TX0, y=TY0, z=TZ, dx=T, dy=TD, dz=TH), CARTON2, (-70, 0, 0), f'{TD} × {TH} mm')
add('T4', 'Pared derecha de la torre', 'Torre', 5, 'caja', dict(x=TX1 - T, y=TY0, z=TZ, dx=T, dy=TD, dz=TH), CARTON2, (70, 0, 0), f'{TD} × {TH} mm, agujero Ø20 para los cables detrás del motor')
add('T5', 'Estante del dispensador', 'Torre', 6, 'tapa_agujero', dict(x=IX0, y=IY0, z=EZ - 2 * T, dx=IX1 - IX0, dy=IY1 - IY0, dz=2 * T, cx=DX, cy=DY, r=D_CUELLO_R + 2), CARTON, (0, 0, -20),
    f'{IX1 - IX0:.0f} × {IY1 - IY0:.0f} mm, cartón doble, agujero Ø{2 * D_CUELLO_R + 4} para el cuello del recipiente, a {EZ - TZ} mm sobre la base')
add('T6', 'Aro de sujeción del recipiente', 'Torre', 7, 'tapa_agujero', dict(x=IX0, y=IY0, z=EZ + 85, dx=IX1 - IX0, dy=IY1 - IY0, dz=2 * T, cx=DX, cy=DY, r=D_CUERPO_R + 2), CARTON2, (0, 0, 30),
    f'{IX1 - IX0:.0f} × {IY1 - IY0:.0f} mm, cartón doble, agujero Ø{2 * D_CUERPO_R + 4}: mantiene el recipiente derecho')
add('T7', 'Tapa de la torre', 'Torre', 7, 'caja', dict(x=TX0 - 2, y=TY0 - 2, z=TZ + TH, dx=TW + 4, dy=TD + 4, dz=15), CARTON2, (0, 0, 170), f'{TW + 4} × {TD + 4} mm con faldón de 15; imán del reed por dentro')
add('T8', 'Cuña del sensor de presencia', 'Torre', 5, 'caja', dict(x=PX - 12.5, y=TY0 - 10, z=TZ + 150, dx=25, dy=10, dz=15), '#7a6a58', (0, -70, 0), 'cuña de 20°, 25 × 42 mm')
# --- Dispensador de cereal (sustituye a la tolva y al sinfín) ---
add('V1', 'Recipiente del dispensador (2 L)', 'Dispensador', 7, 'cil', dict(cx=DX, cy=DY, z=EZ, r=D_CUERPO_R, h=D_HOMBRO - D_TAPA_H), '#dfe8ee', (0, 0, 140),
    f'Ø{2 * D_CUERPO_R} mm aprox.; el hombro apoya en el estante T5 (medidas estimadas: verificar)')
add('V1t', 'Tapa del recipiente', 'Dispensador', 7, 'cil', dict(cx=DX, cy=DY, z=TOPE_Z - D_TAPA_H, r=D_TAPA_R, h=D_TAPA_H), '#2e3236', (0, 0, 160),
    f'Ø{2 * D_TAPA_R} mm aprox.; lleva el sensor de nivel (fase 5)')
add('V2', 'Cuello y cámara de la rueda de paletas', 'Dispensador', 6, 'cil', dict(cx=DX, cy=DY, z=SAL_Z, r=D_CUELLO_R, h=D_SALIDA), '#cfdde6', (0, 0, 140),
    f'Ø{2 * D_CUELLO_R} mm aprox.; el eje de la rueda queda a {D_EJE} mm bajo el hombro, mirando a la derecha')
add('V5', 'Acople (cubo de la perilla)', 'Dispensador', 6, 'cilx', dict(x0=DX + D_CUELLO_R, x1=PLACA_X, cy=DY, cz=EJE_Z, r=9), '#b8bec4', (25, 0, 60),
    'cubo de la perilla original recortado, con agujero Ø5 pegado al eje del motor (encaje en cruz por verificar)')
add('V6', 'Placa del motor (MDF)', 'Dispensador', 6, 'caja', dict(x=PLACA_X, y=DY - 50, z=EZ - 2 * T - 80, dx=4, dy=100, dz=80), MDF, (40, 0, 40), 'MDF 100 × 80 mm colgado bajo el estante, agujero Ø23 a 40 mm del borde de arriba')
add('V3', 'Motor NEMA 17', 'Dispensador', 6, 'caja', dict(x=PLACA_X + 4, y=DY - 21, z=EJE_Z - 21, dx=40, dy=42, dz=42), '#3a3f45', (50, 0, 40), '42 × 42 × 40 mm, eje D de 5 mm')
add('V4', 'Rampa', 'Dispensador', 6, 'rampa', dict(x0=DX, y0=DY, z0=SAL_Z - 8, x1=PX, y1=TY0 - 4, z1=TZ + 75, w=56, h=15), '#c7b48f', (0, -30, 20), 'canal en U de 56 × 15, unos 115 mm, ~30° de caída')
# --- Tapa del plato (fase 8, solo referencia) ---
add('L1', 'Tapa corrediza (fase 8)', 'Tapa (fase 8)', 0, 'caja', dict(x=PX - 75, y=8, z=TZ + 53, dx=150, dy=160, dz=3), '#8fb3c9', (0, 0, 40), '150 × 160 × 3 mm')
add('L2', 'Guía izquierda (fase 8)', 'Tapa (fase 8)', 0, 'caja', dict(x=PX - 88, y=8, z=TZ + 50, dx=10, dy=300, dz=9), '#6f8fa3', (-20, 0, 40), '10 × 300 mm')
add('L3', 'Guía derecha (fase 8)', 'Tapa (fase 8)', 0, 'caja', dict(x=PX + 78, y=8, z=TZ + 50, dx=10, dy=300, dz=9), '#6f8fa3', (20, 0, 40), '10 × 300 mm')

GRUPOS = ['Base', 'Electrónica', 'Marco', 'Torre', 'Dispensador', 'Tapa (fase 8)']

if __name__ == '__main__':
    print(f'Torre x {TX0:.0f}..{TX1:.0f}, y {TY0}..{TY1}, alto {TH}; estante a {EZ - TZ} sobre la base; eje a {EJE_Z - TZ}; salida a {SAL_Z - TZ}; '
          f'tope del recipiente a {TOPE_Z - TZ} (torre {TH}); motor hasta x {PLACA_X + 44} (pared interior {IX1}); recipiente desde x {DX - D_TAPA_R} (pared {IX0})')
