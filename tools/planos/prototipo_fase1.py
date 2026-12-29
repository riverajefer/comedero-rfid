# Planos eléctricos del prototipo básico «fase 1»: sin lector RFID, sin tapa del plato
# y sin sensor de presencia. Reutiliza los esquemas de la interfaz, la báscula y el
# dispensado de sheets.py y redibuja la alimentación, el bus I²C y las vistas generales.
# Uso: python3 tools/planos/prototipo_fase1.py   (desde la raíz del repositorio)
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from lib import S, C
import sheets as base

PLACA = 'DevKit 30 pines'
out_sheets = []  # (id, título, pie, S)

# ---------- Alimentación ----------
s = S(1100, 540, 'Alimentación')
J = s.comp(30, 90, 110, 'J1', 'jack 5,5 × 2,1', R=['+ (centro)', '−'], top=46)
yP, yG = J['+ (centro)'][1], J['−'][1]
s.text(85, 70, 'Fuente 12 V / 3 A', 12, 'middle', 700)
s.wire([J['+ (centro)'], (175, yP)], '12v')
s.add(f'<rect x="175" y="{yP-8}" width="44" height="16" fill="none" stroke="currentColor" stroke-width="1.6"/>')
s.add(f'<line x1="179" y1="{yP+10}" x2="215" y2="{yP-10}" stroke="currentColor" stroke-width="1.4"/>')
s.text(197, yP-16, 'F1  PTC 2 A', 11, 'middle', 600)
s.wire([(219, yP), (260, yP)], '12v')
s.add(f'<polygon points="260,{yP-10} 260,{yP+10} 280,{yP}" fill="none" stroke="currentColor" stroke-width="1.8"/><line x1="281" y1="{yP-10}" x2="281" y2="{yP+10}" stroke="currentColor" stroke-width="2.4"/>')
s.text(271, yP-16, 'D1  1N5822', 11, 'middle', 600)
s.text(266, yP+26, 'franja = cátodo', 10, 'middle')
s.wire([(281, yP), (470, yP)], '12v')
s.dot(340, yP, '12v'); s.cap(340, yP, 'C1  470 µF/25 V', '12v', True)
s.flag(250, yP-46, '12v', '+12V (regleta)')
s.dot(410, yP, '12v'); s.wire([(410, yP), (410, yP-50), (470, yP-50)], '12v')
s.text(478, yP-46, '→ TMC2209 VM (motor del dispensador), cable 20 AWG', 12, weight=600, color=C['12v'])
B = s.comp(480, yP-30, 140, 'Buck 12 → 5 V', 'MP1584 / LM2596', L=['IN+', 'IN−'], R=['OUT+', 'OUT−'], top=46)
s.wire([(470, yP), (470, B['IN+'][1]), B['IN+']], '12v')
s.text(550, B['IN−'][1]+44, 'ajustar a 5,05 V sin carga', 11, 'middle', italic=True)
y5 = B['OUT+'][1]
s.wire([B['OUT+'], (1060, y5)], '5v')
s.dot(680, y5, '5v'); s.cap(680, y5, '470 µF', '5v', True)
s.flag(700, y5-24, '5v', '+5V (riel de A)')
s.note(880, y5-30, ['ESP32 (sin USB), LEDs, 74AHCT125,', 'zumbador y DS1307'], 11.5)
s.dot(820, y5, '5v'); s.wire([(820, y5), (820, y5+70)], '5v', dash=True)
s.text(830, y5+40, 'puente: quitar con USB', 11, weight=700, color=C['12v'])
E = s.comp(760, y5+80, 120, 'ESP32', PLACA, L=['5V', '3V3', 'GND'], top=42)
s.wire([(820, y5+70), (740, y5+70), (740, E['5V'][1]), E['5V']], '5v', dash=True)
s.wire([E['3V3'], (720, E['3V3'][1]), (720, E['3V3'][1]+80), (1060, E['3V3'][1]+80)], '3v3')
s.flag(905, E['3V3'][1]+60, '3v3', '+3V3 (riel de B)')
s.gndw(E['GND'][0]-10, E['GND'][1]); s.wire([E['GND'], (E['GND'][0]-10, E['GND'][1])], 'gnd')
s.note(760, E['3V3'][1]+104, ['HX711, VL53L0X de nivel, VIO del TMC2209', 'y todas las resistencias de pull-up'], 11.5)
yg = 505
s.wire([J['−'], (150, yG), (150, yg), (1060, yg)], 'gnd', w=2.6)
s.wire([B['IN−'], (460, B['IN−'][1]), (460, yg)], 'gnd'); s.dot(460, yg, 'gnd')
s.wire([B['OUT−'], (640, B['OUT−'][1]), (640, yg)], 'gnd'); s.dot(640, yg, 'gnd')
s.text(1060, yg-8, 'GND común (estrella desde C1)', 12, 'end', 700)
out_sheets.append(('alimentacion', 'Alimentación',
    'La fuente entra por J1, pasa por el fusible F1 y el diodo D1 (protección de polaridad) y forma el riel de 12 V, '
    'que solo alimenta el motor y el buck. El buck lo baja a 5 V y el 3,3 V sale del regulador del ESP32. '
    'Nunca USB y el puente de 5V a la vez. Sin lector RFID no hace falta el filtro LC del +5V_RF.', s))


# ---------- Esquemas que no cambian (interfaz, báscula, dispensado) ----------
def reuse(sid, new_id, title, caption, cambios=()):
    for i, t, c, sh in base.sheets:
        if i == sid:
            sh.o = [x.replace('>DevKitC<', f'>{PLACA}<') for x in sh.o]
            for a, b in cambios:
                sh.o = [x.replace(a, b) for x in sh.o]
            out_sheets.append((new_id, title, caption, sh))
            return
    raise KeyError(sid)

reuse('fase-1-interfaz', 'interfaz', 'LEDs, zumbador y botones',
      'El 74AHCT125 sube la señal de 3,3 V del GPIO23 a 5 V para la cadena de tres WS2812B. El GPIO4 activa el '
      'zumbador a través del transistor Q1. Cada botón une su GPIO a GND, con una resistencia de 10 kΩ que lo '
      'mantiene en alto cuando está suelto.',
      [('SET (BTN_SET)', 'SET / tara (BTN_SET)')])
reuse('fase-4-bascula', 'bascula', 'Báscula',
      'La celda de carga va al HX711 por sus cuatro hilos de color. El HX711 se alimenta a 3,3 V y entrega la '
      'lectura al ESP32 por DT (GPIO32) y SCK (GPIO33).')
reuse('fase-6-dispensado', 'dispensado', 'Dispensador y reed de la tapa de la torre',
      'El TMC2209 recibe STEP, DIR y EN del ESP32 y mueve el NEMA 17 a 1/8 de paso (MS1 y MS2 a GND). Su potencia '
      'sale directamente del riel de 12 V con un condensador de 100 µF pegado al driver; la lógica va a 3,3 V. El reed '
      'lleva el GPIO39 a GND cuando el imán de la tapa de la torre está cerca.',
      [('Reed de la tapa de la tolva', 'Reed de la tapa de la torre'), ('HOPPER_REED', 'LID_REED')])

# ---------- Bus I²C: nivel y reloj ----------
s = S(1000, 420, 'I2C')
E = s.comp(30, 60, 130, 'ESP32', PLACA, R=['GPIO21', 'GPIO22', 'GPIO19'], top=40)
ySDA, ySCL = E['GPIO21'][1], E['GPIO22'][1]
s.wire([E['GPIO21'], (960, ySDA)], 'i2c', w=2.6); s.wire([E['GPIO22'], (960, ySCL)], 'i2c', w=2.6)
s.text(960, ySDA-6, 'SDA', 12, 'end', 700, C['i2c']); s.text(960, ySCL+16, 'SCL', 12, 'end', 700, C['i2c'])
ytop = 200
mods = [(420, 'VL53L0X (GY-530)', 'nivel del depósito → 0x29', ['SDA', 'SCL', 'XSHUT', 'VIN', 'GND'], '3v3'),
        (720, 'DS1307', 'reloj → 0x68 (EEPROM 0x50)', ['SDA', 'SCL', 'VCC', 'GND'], '5v')]
for x, n, sub, pins, red in mods:
    M = s.comp(x, ytop, 170, n, sub, L=pins, top=44)
    s.wire([M['SDA'], (x-22, M['SDA'][1]), (x-22, ySDA)], 'i2c'); s.dot(x-22, ySDA, 'i2c')
    s.wire([M['SCL'], (x-36, M['SCL'][1]), (x-36, ySCL)], 'i2c'); s.dot(x-36, ySCL, 'i2c')
    if 'XSHUT' in M:
        ye = E['GPIO19'][1]; yl = M['XSHUT'][1]; xx = x-50
        s.wire([E['GPIO19'], (200, ye), (200, ytop-16), (xx, ytop-16), (xx, yl), M['XSHUT']], 'sig')
        s.text(xx-6, yl-6, 'GPIO19', 10.5, 'end', 600, C['sig'])
    vk = 'VIN' if 'VIN' in M else 'VCC'
    s.wire([M[vk], (x-62, M[vk][1])], red); s.text(x-66, M[vk][1]+4, '+3V3' if red == '3v3' else '+5V', 10.5, 'end', 700, C[red])
    s.wire([M['GND'], (x-62, M['GND'][1])], 'gnd'); s.text(x-66, M['GND'][1]+4, 'GND', 10.5, 'end', 700)
s.note(40, ytop+20, ['Sin pull-ups externas:', 'las traen los GY-530.', '', 'Si el DS1307 trae', 'pull-ups a 5 V en', 'SDA y SCL, quítalas.', '', 'DS1307 a 5 V con su', 'pila CR2032.', '', '100 nF entre VCC y GND', 'de cada módulo.'], 11.5)
s.note(420, ytop+190, ['El VL53L0X va pegado por dentro de la tapa del recipiente, mirando al pienso.'], 11.5)
out_sheets.append(('i2c', 'Bus I²C: sensor de nivel y reloj',
    'El sensor de nivel y el reloj comparten SDA (GPIO21) y SCL (GPIO22). Con un solo VL53L0X no hay que cambiar '
    'direcciones: queda en 0x29, y su XSHUT va al GPIO19 para poder reiniciarlo y para no recablear cuando se añada '
    'el sensor de presencia.', s))

# ---------- Vista general: señales ----------
s = S(1180, 560, 'Señales')
left = [('HX711', 'báscula', [('32', 'HX_DT', 'DT', 'sig'), ('33', 'HX_SCK', 'SCK', 'sig')]),
        ('Bus I²C', 'VL53L0X de nivel + DS1307', [('21', 'SDA', 'SDA', 'i2c'), ('22', 'SCL', 'SCL', 'i2c'), ('19', 'XSHUT2', 'XSHUT nivel', 'sig')]),
        ('Interfaz', 'LEDs, zumbador, botones', [('23', 'LED_DIN', 'U1 → LEDs', 'sig'), ('4', 'BUZ', 'Q1 → zumbador', 'sig'), ('34', 'BTN_FEED', 'botón RACIÓN', 'sig'), ('35', 'BTN_SET', 'botón SET', 'sig')])]
right = [('TMC2209', 'dispensador (NEMA 17)', [('26', 'STEP', 'STEP', 'sig'), ('25', 'DIR', 'DIR', 'sig'), ('27', 'EN', 'EN', 'sig')]),
         ('Reed', 'tapa de la torre', [('39', 'LID_REED', 'reed', 'sig')]),
         ('Reservados', 'para después: no conectar', [('16', 'RF_RX', 'lector RFID', 'gnd'), ('18', 'XSHUT1', 'sensor de presencia', 'gnd'), ('13·17·14·15', '', 'motor de la tapa', 'gnd'), ('36·5', '', 'finales de la tapa', 'gnd')])]
pitch, gap = 30, 22
def place(groups):
    rows, y = [], 0
    for g in groups:
        rows.append((g, y)); y += len(g[2])*pitch+gap
    return rows, y
lr, lh = place(left); rr, rh = place(right)
H = max(lh, rh); y0 = 70; ex, ew = 500, 180
s.add(f'<rect x="{ex}" y="{y0}" width="{ew}" height="{H+40}" rx="6" fill="currentColor" fill-opacity="0.06" stroke="currentColor" stroke-width="1.8"/>')
s.text(ex+ew/2, y0+24, 'ESP32 ' + PLACA, 14, 'middle', 800)
for g, yy in lr:
    for i, (gp, net, mp, kind) in enumerate(g[2]):
        y = y0+40+yy+i*pitch
        s.text(ex+8, y+4, 'GPIO'+gp, 12, weight=600)
        s.wire([(ex, y), (330, y)], kind); s.text(ex-10, y-5, net, 10.5, 'end', 600, C[kind])
    top = y0+40+yy-20; h = len(g[2])*pitch+10
    s.add(f'<rect x="40" y="{top}" width="290" height="{max(h,44)}" rx="6" fill="currentColor" fill-opacity="0.06" stroke="currentColor" stroke-width="1.6"/>')
    s.text(52, top+17, g[0], 13, weight=700); s.text(52, top+32, g[1], 10.5)
    for i, p in enumerate(g[2]): s.text(322, y0+40+yy+i*pitch+4, p[2], 11, 'end')
for g, yy in rr:
    reservado = g[0] == 'Reservados'
    for i, (gp, net, mp, kind) in enumerate(g[2]):
        y = y0+40+yy+i*pitch
        s.text(ex+ew-8, y+4, 'GPIO'+gp, 12, 'end', 600)
        s.wire([(ex+ew, y), (850, y)], kind, w=1.4 if reservado else 2.2, dash=reservado)
        if net: s.text(ex+ew+10, y-5, net, 10.5, 'start', 600, C[kind])
    top = y0+40+yy-20; h = len(g[2])*pitch+10
    extra = ' stroke-dasharray="6 4"' if reservado else ''
    s.add(f'<rect x="850" y="{top}" width="290" height="{max(h,44)}" rx="6" fill="currentColor" fill-opacity="0.03" stroke="currentColor" stroke-width="1.6"{extra}/>')
    s.text(1128, top+17, g[0], 13, 'end', 700); s.text(1128, top+32, g[1], 10.5, 'end')
    for i, p in enumerate(g[2]): s.text(858, y0+40+yy+i*pitch+4, p[2], 11)
s.h = y0+H+80
s.text(40, 40, 'Cada línea continua es un cable del ESP32 a un módulo. Las discontinuas quedan libres para el RFID, la presencia y la tapa.', 12)
out_sheets.append(('senales', 'Vista general: señales del ESP32',
    'Los 14 GPIO que usa este prototipo, agrupados por módulo. Son los mismos del comedero completo; los pines '
    'reservados se quedan sin conectar.', s))

# ---------- Vista general: alimentación ----------
s = S(1180, 470, 'Árbol de alimentación')
def node(x, y, w, t, sub, net):
    c = C[net]
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="46" rx="6" fill="{c}" fill-opacity="0.10" stroke="{c}" stroke-width="1.8"/>')
    s.text(x+w/2, y+20, t, 13, 'middle', 700); s.text(x+w/2, y+36, sub, 10.5, 'middle')
def load(x, y, t, sub=''):
    s.add(f'<rect x="{x}" y="{y}" width="230" height="40" rx="6" fill="currentColor" fill-opacity="0.06" stroke="currentColor" stroke-width="1.4"/>')
    s.text(x+10, y+17, t, 12.5, weight=600)
    if sub: s.text(x+10, y+32, sub, 10.5)
node(30, 60, 150, 'Fuente 12 V / 3 A', 'J1 → F1 → D1 → C1', '12v')
node(260, 60, 150, '+12V', 'regleta, cable 20 AWG', '12v')
s.wire([(180, 83), (260, 83)], '12v', w=3)
load(490, 30, 'TMC2209 VM → NEMA 17', '~0,7 A al girar')
s.wire([(410, 83), (450, 83), (450, 50), (490, 50)], '12v', w=3)
node(490, 110, 150, 'Buck 12 → 5 V', '5,05 V, ≥3 A', '5v')
s.wire([(450, 83), (450, 133), (490, 133)], '12v', w=3)
node(700, 110, 120, '+5V', 'riel superior de A', '5v')
s.wire([(640, 133), (700, 133)], '5v', w=3)
loads5 = [('ESP32 pin 5V', 'solo sin USB · ~250 mA con Wi-Fi'), ('WS2812B ×3 + 74AHCT125', '~60 mA'),
          ('Zumbador', '~30 mA'), ('DS1307', '~2 mA')]
for i, (t, sub) in enumerate(loads5):
    y = 30+i*52
    load(900, y, t, sub); s.wire([(820, 133), (860, 133), (860, y+20), (900, y+20)], '5v', w=2.4)
node(490, 330, 150, 'Regulador del ESP32', 'desde USB o desde 5V', '3v3')
node(700, 330, 120, '+3V3', 'riel inferior de B', '3v3')
s.wire([(640, 353), (700, 353)], '3v3', w=3)
s.wire([(565, 156), (565, 330)], '5v', w=2.4, dash=True)
s.text(575, 250, '5V del ESP32', 11, weight=600, color=C['5v'])
loads3 = [('HX711', 'báscula'), ('VL53L0X de nivel', 'sensor del depósito'), ('VIO del TMC2209 + pull-ups', 'lógica')]
for i, (t, sub) in enumerate(loads3):
    y = 320+i*48
    load(900, y, t, sub); s.wire([(820, 353), (860, 353), (860, y+20), (900, y+20)], '3v3', w=2.4)
s.note(30, 170, ['GND: una sola tierra para todo,', 'en estrella desde C1. Los GND de', 'los dos rieles de protoboard unidos.', '',
                 'Los 12 V no pasan por la protoboard.', '', 'Consumos aproximados: el total', 'queda muy por debajo de los 3 A', 'de la fuente.'], 12)
out_sheets.append(('general-alimentacion', 'Vista general: árbol de alimentación',
    'De dónde sale la energía de cada módulo: el riel de 12 V alimenta solo el motor del dispensador y el buck; el 5 V, '
    'la lógica de 5 V y el reloj; y el 3,3 V del regulador del ESP32, los sensores.', s))

orden = ['general-alimentacion', 'senales', 'alimentacion', 'interfaz', 'bascula', 'i2c', 'dispensado']
D = {sid: (t, c, sh) for sid, t, c, sh in out_sheets}
out = os.path.join(here, '..', '..', 'docs', 'planos', 'prototipo-fase1')
os.makedirs(out, exist_ok=True)
md = ['# Planos eléctricos del prototipo básico (fase 1)', '',
      'Sin lector RFID, sin tapa del plato y sin sensor de presencia. Mismos pines que el comedero completo.', '',
      '**Colores de los cables:** rojo +12V · naranja +5V · amarillo +3V3 · negro GND · azul señales · verde bus I²C · morado motores.', '',
      'Se generan con `python3 tools/planos/prototipo_fase1.py`.', '']
for n, sid in enumerate(orden, 1):
    t, c, sh = D[sid]
    svg = sh.svg(t).replace('style="max-width:100%;height:auto;color:#141210">',
                            f'style="max-width:100%;height:auto;color:#141210"><rect width="{sh.w}" height="{sh.h}" fill="#ffffff"/>', 1)
    name = f'{n}-{sid}.svg'
    open(os.path.join(out, name), 'w').write(svg)
    md += [f'## {t}', '', f'![{t}]({name})', '', c, '']
open(os.path.join(out, 'README.md'), 'w').write('\n'.join(md))
print('Planos exportados en docs/planos/prototipo-fase1/')
