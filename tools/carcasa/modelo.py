# Modelo de la carcasa de cartón del prototipo (fuente única de medidas).
# Ejes: x de izquierda a derecha, y de delante hacia atrás, z hacia arriba desde la mesa. mm.
T = 2          # grosor del cartón paja
BZ = 50        # altura de la base (cara superior)

# Cada pieza: id, nombre, grupo, paso de montaje, tipo, geometría, color, desplazamiento de despiece (dx,dy,dz)
P = []
def add(id, nombre, grupo, paso, tipo, geo, color, exp, medidas, cant=1):
    P.append(dict(id=id, nombre=nombre, grupo=grupo, paso=paso, tipo=tipo, geo=geo, color=color, exp=exp, medidas=medidas, cant=cant))

CARTON, CARTON2, MDF = '#b9a88a', '#a8977a', '#c9a46a'
# --- Base ---
add('B1', 'Tapa de la base', 'Base', 2, 'tapa_agujero', dict(x=0, y=0, z=BZ - T, dx=240, dy=300, dz=T, cx=120, cy=95, r=80, pas=(214, 255, 22, 40)), CARTON, (0, 0, 40),
    '240 × 300 mm, agujero Ø160 y paso de cables 22 × 40 a la derecha de la torre')
add('B2', 'Faldón delantero', 'Base', 2, 'caja', dict(x=0, y=0, z=0, dx=240, dy=T, dz=BZ - T), CARTON2, (0, -40, 0), '240 × 48 mm (parte del recorte de la base)')
add('B3', 'Faldón trasero', 'Base', 2, 'caja', dict(x=0, y=300 - T, z=0, dx=240, dy=T, dz=BZ - T), CARTON2, (0, 40, 0), '240 × 48 mm, ventana 160 × 30 y jack')
add('B4', 'Faldón izquierdo', 'Base', 2, 'caja', dict(x=0, y=0, z=0, dx=T, dy=300, dz=BZ - T), CARTON2, (-40, 0, 0), '300 × 48 mm (parte del recorte de la base)')
add('B5', 'Faldón derecho', 'Base', 2, 'caja', dict(x=240 - T, y=0, z=0, dx=T, dy=300, dz=BZ - T), CARTON2, (40, 0, 0), '300 × 48 mm (parte del recorte de la base)')
add('B6', 'Fondo de la base', 'Base', 1, 'caja', dict(x=T, y=T, z=0, dx=236, dy=296, dz=2 * T), CARTON, (0, 0, -60), '236 × 296 mm, cartón doble, desmontable con velcro')
# --- Báscula y electrónica (contexto) ---
add('E1', 'Bandeja de electrónica', 'Electrónica', 3, 'caja', dict(x=4, y=170, z=2 * T, dx=230, dy=125, dz=2 * T), CARTON, (0, 30, -30), '230 × 125 mm, cartón doble')
add('E2', 'Protoboard A', 'Electrónica', 3, 'caja', dict(x=10, y=176, z=3 * T + 2, dx=165, dy=55, dz=9), '#f4f1ea', (0, 30, -30), '165 × 55 mm')
add('E3', 'Protoboard B', 'Electrónica', 3, 'caja', dict(x=10, y=246, z=3 * T + 2, dx=165, dy=55, dz=9), '#f4f1ea', (0, 30, -30), '165 × 55 mm')
add('E4', 'Calza de cartón + MDF de la celda', 'Electrónica', 3, 'caja', dict(x=20, y=55, z=2 * T, dx=200, dy=80, dz=17), MDF, (0, 0, -30), 'MDF 200 × 80 mm sobre calza de ~13 mm')
add('E5', 'Celda de carga', 'Electrónica', 3, 'caja', dict(x=80, y=88.5, z=26, dx=80, dy=13, dz=13), '#9aa3ad', (0, 0, -15), '80 × 13 × 13 mm')
add('E6', 'Plataforma del plato', 'Electrónica', 3, 'cil', dict(cx=120, cy=95, z=BZ - 5, r=78, h=5), CARTON, (0, 0, 25), '2 discos Ø156 mm pegados')
add('E7', 'Plato de cerámica', 'Electrónica', 3, 'plato', dict(cx=120, cy=95, z=BZ, r=72, h=50), '#eef0f2', (0, 0, 70), 'Ø144 × 50 mm')
# --- Marco en U ---
add('M1', 'Borde delantero del marco', 'Marco', 4, 'caja', dict(x=29, y=6, z=BZ, dx=182, dy=T, dz=45), CARTON2, (0, -45, 20), '182 × 45 mm (antena por dentro)')
add('M2', 'Pared izquierda del marco', 'Marco', 4, 'caja', dict(x=29, y=6, z=BZ, dx=T, dy=174, dz=80), CARTON2, (-45, 0, 20), '174 × 80 mm')
add('M3', 'Pared derecha del marco', 'Marco', 4, 'caja', dict(x=211 - T, y=6, z=BZ, dx=T, dy=174, dz=80), CARTON2, (45, 0, 20), '174 × 80 mm')
add('M4', 'Antena del lector', 'Marco', 4, 'caja', dict(x=97.5, y=8, z=BZ + 8, dx=45, dy=1.5, dz=30), '#7a6a58', (0, -45, 20), 'bobina ~45 × 30 mm')
# --- Torre ---
TZ = BZ
add('T1', 'Pared delantera de la torre', 'Torre', 5, 'pared_ranura', dict(x=30, y=180, z=TZ, dx=180, dy=T, dz=350, hx=38, hz=50, hw=164, hh=30), CARTON, (0, -70, 0), '180 × 350 mm, hueco 164 × 30 a ras del plato')
add('T2', 'Pared trasera (puerta)', 'Torre', 5, 'caja', dict(x=30, y=310 - T, z=TZ, dx=180, dy=T, dz=350), CARTON, (0, 70, 0), '180 × 350 mm, puerta 150 × 300')
add('T3', 'Pared izquierda de la torre', 'Torre', 5, 'caja', dict(x=30, y=180, z=TZ, dx=T, dy=130, dz=350), CARTON2, (-70, 0, 0), '130 × 350 mm')
add('T4', 'Pared derecha de la torre', 'Torre', 5, 'caja', dict(x=210 - T, y=180, z=TZ, dx=T, dy=130, dz=350), CARTON2, (70, 0, 0), '130 × 350 mm, agujero Ø20 para los cables sobre el estante')
add('T5', 'Estante del sinfín', 'Torre', 6, 'caja', dict(x=32, y=182, z=TZ + 100, dx=176, dy=126, dz=2 * T), CARTON, (0, 0, -20), '176 × 126 mm, cartón doble, hueco 36 × 26')
add('T6', 'Travesaño delantero de la tolva', 'Torre', 6, 'caja', dict(x=32, y=182, z=TZ + 325, dx=176, dy=2 * T, dz=20), CARTON2, (0, -30, 30), '176 × 20 mm, cartón doble')
add('T6b', 'Travesaño trasero de la tolva', 'Torre', 6, 'caja', dict(x=32, y=308 - 2 * T, z=TZ + 325, dx=176, dy=2 * T, dz=20), CARTON2, (0, 30, 30), '176 × 20 mm, cartón doble')
add('T7', 'Tapa de la torre', 'Torre', 7, 'caja', dict(x=28, y=178, z=TZ + 350, dx=184, dy=134, dz=15), CARTON2, (0, 0, 170), '184 × 134 mm con faldón de 15, agujero Ø10 para el sensor')
add('T8', 'Cuña del sensor de presencia', 'Torre', 5, 'caja', dict(x=107.5, y=170, z=TZ + 150, dx=25, dy=10, dz=15), '#7a6a58', (0, -70, 0), 'cuña de 20°, 25 × 42 mm')
# --- Tolva y sinfín ---
add('V1', 'Tolva', 'Tolva', 7, 'tolva', dict(cx=120, cy=245, z0=TZ + 145, z1=TZ + 345, w0=50, d0=40, w1=160, d1=110), '#d9c9a8', (0, 0, 110), 'boca 160 × 110 con pestañas de 8 mm, salida 50 × 40, alto 200 (~1,7 L)')
add('V2', 'Tubo del sinfín', 'Tolva', 6, 'cilx', dict(x0=62, x1=160, cy=245, cz=TZ + 124, r=20), '#d0d4d8', (0, 0, 50), 'Ø40 × 98 mm')
add('V3', 'Motor NEMA 17', 'Tolva', 6, 'caja', dict(x=162, y=224, z=TZ + 103, dx=40, dy=42, dz=42), '#3a3f45', (40, 0, 50), '42 × 42 × 40 mm')
add('V4', 'Rampa', 'Tolva', 6, 'rampa', dict(x0=80, y0=245, z0=TZ + 98, x1=120, y1=165, z1=TZ + 70, w=36, h=15), '#c7b48f', (0, -30, 20), 'canal en U de 36 × 15, unos 95 mm')
# --- Tapa del plato (fase 8, solo referencia) ---
add('L1', 'Tapa corrediza (fase 8)', 'Tapa (fase 8)', 0, 'caja', dict(x=45, y=8, z=TZ + 53, dx=150, dy=160, dz=3), '#8fb3c9', (0, 0, 40), '150 × 160 × 3 mm')
add('L2', 'Guía izquierda (fase 8)', 'Tapa (fase 8)', 0, 'caja', dict(x=32, y=8, z=TZ + 50, dx=10, dy=300, dz=9), '#6f8fa3', (-20, 0, 40), '10 × 300 mm')
add('L3', 'Guía derecha (fase 8)', 'Tapa (fase 8)', 0, 'caja', dict(x=198, y=8, z=TZ + 50, dx=10, dy=300, dz=9), '#6f8fa3', (20, 0, 40), '10 × 300 mm')

GRUPOS = ['Base', 'Electrónica', 'Marco', 'Torre', 'Tolva', 'Tapa (fase 8)']

if __name__ == '__main__':
    import json
    print(json.dumps(P, ensure_ascii=False)[:300])
