# Planos de despiece (patrones de corte) de la carcasa en SVG, con cotas en mm.
import html, math
FONT = 'font-family="Schibsted Grotesk,system-ui,sans-serif"'
CUT, FOLD, DIM, HOLE = 'currentColor', '#2f6fd6', '#c8371e', 'currentColor'

class D:
    def __init__(s, w, h): s.w, s.h, s.o = w, h, []
    def a(s, x): s.o.append(x)
    def t(s, x, y, txt, size=11, anchor='middle', weight=400, color='currentColor', rot=0):
        tr = f' transform="rotate({rot} {x} {y})"' if rot else ''
        s.a(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{color}"{tr}>{html.escape(txt)}</text>')
    def poly(s, pts, fill=True):
        p = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        f = 'fill="#c9b48e" fill-opacity="0.28"' if fill else 'fill="none"'
        s.a(f'<polygon points="{p}" {f} stroke="{CUT}" stroke-width="1.4" stroke-linejoin="round"/>')
    def rect(s, x, y, w, h, fill=True): s.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill)
    def hole_rect(s, x, y, w, h): s.a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" fill="var(--bg,#fff)" stroke="{HOLE}" stroke-width="1.3"/>')
    def hole_c(s, cx, cy, r): s.a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="var(--bg,#fff)" stroke="{HOLE}" stroke-width="1.3"/>')
    def fold(s, x1, y1, x2, y2): s.a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{FOLD}" stroke-width="1.3" stroke-dasharray="6 4"/>')
    def cut(s, pts): s.a(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{CUT}" stroke-width="1.4"/>')
    def dim(s, x1, y1, x2, y2, txt, off=14):
        # cota entre dos puntos (horizontal o vertical), desplazada 'off'
        if abs(y1 - y2) < 0.01:
            y = y1 + off
            s.a(f'<g stroke="{DIM}" stroke-width="1"><line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x1:.1f}" y2="{y+(4 if off>0 else -4):.1f}"/><line x1="{x2:.1f}" y1="{y2:.1f}" x2="{x2:.1f}" y2="{y+(4 if off>0 else -4):.1f}"/><line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y:.1f}" marker-start="url(#fl)" marker-end="url(#fl)"/></g>')
            s.t((x1 + x2) / 2, y - 4, txt, 10.5, weight=600, color=DIM)
        else:
            x = x1 + off
            s.a(f'<g stroke="{DIM}" stroke-width="1"><line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x+(4 if off>0 else -4):.1f}" y2="{y1:.1f}"/><line x1="{x2:.1f}" y1="{y2:.1f}" x2="{x+(4 if off>0 else -4):.1f}" y2="{y2:.1f}"/><line x1="{x:.1f}" y1="{y1:.1f}" x2="{x:.1f}" y2="{y2:.1f}" marker-start="url(#fl)" marker-end="url(#fl)"/></g>')
            s.t(x - 4, (y1 + y2) / 2, txt, 10.5, weight=600, color=DIM, rot=-90)
    def label(s, x, y, nombre, sub=''):
        s.t(x, y, nombre, 13, weight=700)
        if sub: s.t(x, y + 15, sub, 10.5)
    def svg(s, aria, standalone=False):
        defs = f'<defs><marker id="fl" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L9 5 L0 9 z" fill="{DIM}"/></marker></defs>'
        st = 'max-width:100%;height:auto' + (';color:#141210' if standalone else '')
        bg = f'<rect width="{s.w}" height="{s.h}" fill="#ffffff"/>' if standalone else ''
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" role="img" aria-label="{html.escape(aria)}" {FONT} style="{st}">{defs}{bg}{"".join(s.o)}</svg>'

def leyenda(d, x, y):
    d.a(f'<line x1="{x}" y1="{y}" x2="{x+30}" y2="{y}" stroke="{CUT}" stroke-width="1.4"/>'); d.t(x + 36, y + 4, 'corte', 11, 'start')
    d.fold(x + 90, y, x + 120, y); d.t(x + 126, y + 4, 'doblez (marcar con el lomo del cúter)', 11, 'start')
    d.a(f'<line x1="{x+340}" y1="{y}" x2="{x+370}" y2="{y}" stroke="{DIM}" stroke-width="1" marker-start="url(#fl)" marker-end="url(#fl)"/>'); d.t(x + 376, y + 4, 'cota en mm', 11, 'start')

SHEETS = []

# ---------- Hoja 1: base ----------
d = D(760, 640); leyenda(d, 20, 22)
ox, oy, F = 120, 100, 48
# cruz: centro 240 x 300 (delante abajo)
pts = [(ox, oy), (ox + 240, oy), (ox + 240, oy - F), (ox, oy - F)]
d.poly([(ox, oy - F), (ox + 240, oy - F), (ox + 240, oy), (ox + 240 + F, oy), (ox + 240 + F, oy + 300), (ox + 240, oy + 300), (ox + 240, oy + 300 + F),
        (ox, oy + 300 + F), (ox, oy + 300), (ox - F, oy + 300), (ox - F, oy), (ox, oy)])
for (x1, y1, x2, y2) in ((ox, oy, ox + 240, oy), (ox, oy + 300, ox + 240, oy + 300), (ox, oy, ox, oy + 300), (ox + 240, oy, ox + 240, oy + 300)): d.fold(x1, y1, x2, y2)
d.hole_c(ox + 120, oy + 300 - 95, 80)
d.hole_rect(ox + 214, oy + 300 - 295, 22, 40)
d.hole_rect(ox + 40, oy - F + 9, 160, 30)        # ventana en el faldón trasero
d.hole_rect(ox + 212, oy - F + 18, 12, 12)       # jack
d.t(ox + 120, oy + 300 + F - 16, 'DELANTE', 11, weight=700)
d.t(ox + 120, oy - F + 52, '', 10)
d.t(ox + 120, oy + 300 - 95 - 20, 'Ø160 (plataforma del plato)', 10.5, weight=600)
d.t(ox + 196, oy + 300 - 277, 'cables', 9.5, 'end'); d.t(ox + 196, oy + 300 - 265, '22 × 40', 9.5, 'end')
d.t(ox + 120, oy - F + 27, 'ventana 160 × 30', 9.5); d.t(ox + 218, oy - F + 44, 'jack', 9.5)
d.dim(ox, oy + 300 + F, ox + 240, oy + 300 + F, '240', 18)
d.dim(ox - F, oy, ox - F, oy + 300, '300', -16)
d.dim(ox + 240, oy - F, ox + 240, oy, '48', 64)
d.dim(ox + 240, oy + 300, ox + 240, oy + 300 - 95, '95', 74)
d.a(f'<g stroke="#c8371e" stroke-width="1"><line x1="{ox+110}" y1="{oy+205}" x2="{ox+130}" y2="{oy+205}"/><line x1="{ox+120}" y1="{oy+195}" x2="{ox+120}" y2="{oy+215}"/><line x1="{ox+120}" y1="{oy+205}" x2="{ox+314}" y2="{oy+205}" stroke-dasharray="2 3"/></g>')
d.t(ox + 120, oy + 300 - 95 + 30, 'centrado de lado a lado', 9.5)
d.dim(ox + 240 + F, oy + 300 - 95, ox + 240 + F, oy + 300, '', 0) if False else None
d.label(ox + 120, oy + 300 + F + 48, 'B1–B5 · Base', '1 pieza: tapa y 4 faldones; recorta los cuadrados de las esquinas')
# fondo
fx, fy = 470, 120
d.rect(fx, fy, 236 * 0.9, 296 * 0.9)
d.dim(fx, fy + 296 * 0.9, fx + 236 * 0.9, fy + 296 * 0.9, '236', 16)
d.dim(fx + 236 * 0.9, fy, fx + 236 * 0.9, fy + 296 * 0.9, '296', 16)
d.t(fx + 106, fy + 140, 'escala 0,9', 10)
d.label(fx + 106, fy + 296 * 0.9 + 50, 'B6 · Fondo de la base', '2 piezas pegadas (doble); va con velcro, no se pega')
SHEETS.append(('despiece-base', 'Despiece · base', 'La base sale de una sola pieza en cruz: el centro es la tapa y las cuatro alas, dobladas hacia abajo, son los faldones. El fondo va aparte, doble.', d))

# ---------- Hoja 2: torre ----------
d = D(820, 700); leyenda(d, 20, 22)
ox, oy, H, TB = 40, 70, 350, 15
segs = [('pestaña', 15), ('T1 delantera', 180), ('T4 derecha', 130), ('T2 trasera', 180), ('T3 izquierda', 130)]
W = sum(w for _, w in segs)
x = ox
d.poly([(ox, oy + 8), (ox + 15, oy), (ox + W, oy), (ox + W, oy + H + TB), (ox + 15, oy + H + TB), (ox + 15, oy + H), (ox, oy + H - 8)])
xs = [ox]
for n, w in segs: xs.append(xs[-1] + w)
for xx in xs[1:-1]: d.fold(xx, oy, xx, oy + H)
d.fold(ox + 15, oy + H, ox + W, oy + H)
for i, (n, w) in enumerate(segs):
    if i: d.t((xs[i] + xs[i + 1]) / 2, oy + 24, n, 11.5, weight=700)
# T1: hueco 164 x 30 a 50 mm de la base
x1 = xs[1]
d.hole_rect(x1 + 8, oy + H - 80, 164, 30); d.t(x1 + 90, oy + H - 61, 'hueco 164 × 30', 10)
d.hole_c(x1 + 90, oy + H - 150, 4); d.t(x1 + 90, oy + H - 162, 'cable del sensor Ø8', 9.5)
d.dim(x1 + 8, oy + H - 80, x1 + 172, oy + H - 80, '164', -10)
d.dim(x1 + 172, oy + H - 50, x1 + 172, oy + H, '50', 22)
d.dim(x1 + 172, oy + H - 80, x1 + 172, oy + H - 50, '30', 22)
x4 = xs[2]
d.hole_c(x4 + 110, oy + H - 120, 10); d.t(x4 + 96, oy + H - 116, 'cables Ø20', 9.5, 'end'); d.t(x4 + 100, oy + H - 92, 'a 120 de abajo', 9.5, 'end')
# T2: puerta en U
x2 = xs[3]
d.cut([(x2 + 15, oy + 30), (x2 + 15, oy + 330), (x2 + 165, oy + 330), (x2 + 165, oy + 30)])
d.fold(x2 + 15, oy + 30, x2 + 165, oy + 30)
d.t(x2 + 90, oy + 190, 'puerta 150 × 300', 10.5, weight=600); d.t(x2 + 90, oy + 205, '(bisagra arriba)', 9.5)
for i in range(1, 5):
    d.dim(xs[i], oy + H + TB, xs[i + 1], oy + H + TB, str(segs[i][1]), 18)
d.dim(ox + W, oy, ox + W, oy + H, '350', 16)
d.dim(ox + W, oy + H, ox + W, oy + H + TB, '15', 16)
d.t(ox + W / 2, oy + H + TB + 50, 'pestañas de 15 mm abajo: corta una V en cada doblez vertical, dóblalas hacia fuera y pégalas a la base', 10.5)
d.label(ox + W / 2, oy + H + TB + 78, 'T1–T4 · Torre', '1 tira de 635 × 365 mm; se dobla en tubo de 180 × 130 y se cierra con la pestaña')
# Tapa de la torre (cruz 184 x 134 + 15)
cx, cy, f = 300, 560, 15
s_ = 0.6
w_, h_ = 184 * s_, 134 * s_
d.poly([(cx, cy - f), (cx + w_, cy - f), (cx + w_, cy), (cx + w_ + f, cy), (cx + w_ + f, cy + h_), (cx + w_, cy + h_), (cx + w_, cy + h_ + f), (cx, cy + h_ + f), (cx, cy + h_), (cx - f, cy + h_), (cx - f, cy), (cx, cy)])
for (a, b, c_, e) in ((cx, cy, cx + w_, cy), (cx, cy + h_, cx + w_, cy + h_), (cx, cy, cx, cy + h_), (cx + w_, cy, cx + w_, cy + h_)): d.fold(a, b, c_, e)
d.hole_c(cx + w_ / 2, cy + h_ / 2, 5 * s_ * 1.6)
d.dim(cx, cy + h_ + f, cx + w_, cy + h_ + f, '184', 14); d.dim(cx + w_ + f, cy, cx + w_ + f, cy + h_, '134', 14)
d.t(cx + w_ + 60, cy + 20, 'T7 · Tapa de la torre (escala 0,6)', 12.5, 'start', 700)
d.t(cx + w_ + 60, cy + 36, 'faldones de 15 mm; agujero Ø10 en el centro para el sensor de nivel;', 10.5, 'start')
d.t(cx + w_ + 60, cy + 51, 'imán pegado por dentro en una esquina, frente al reed', 10.5, 'start')
SHEETS.append(('despiece-torre', 'Despiece · torre y su tapa', 'Las cuatro paredes de la torre salen de una sola tira doblada. La pared delantera lleva el hueco por donde caen el pienso y pasará la tapa del plato; la trasera, una puerta de servicio.', d))

# ---------- Hoja 3: tolva ----------
d = D(820, 420); leyenda(d, 20, 22)
def trap(x, y, top, bot, h, tabs=False, lip=0):
    a = (top - bot) / 2
    pts = [(x, y), (x + top, y), (x + top - a, y + h), (x + a, y + h)]
    d.poly(pts)
    if lip:
        d.poly([(x, y), (x + top, y), (x + top, y - lip), (x, y - lip)]); d.fold(x, y, x + top, y)
    if tabs:
        ang = math.atan2(h, a); n = 10
        for (p, q, sgn) in ((pts[0], pts[3], -1), (pts[1], pts[2], 1)):
            nx, ny = (q[1] - p[1]), -(q[0] - p[0]); L = math.hypot(nx, ny); nx, ny = nx / L * n * sgn, ny / L * n * sgn
            d.poly([p, q, (q[0] + nx, q[1] + ny + 0), (p[0] + nx, p[1] + ny)]); d.fold(p[0], p[1], q[0], q[1])
    d.dim(x, y + h, x + top, y + h, '', 0) if False else None
    return pts
s_ = 1
p = trap(60, 90, 160, 50, 203, lip=8); d.dim(60, 82, 220, 82, '160', -14); d.dim(60 + 55, 293, 60 + 105, 293, '50', 16); d.dim(225, 90, 225, 293, '203', 10)
d.label(140, 360, 'Delantera y trasera ×2', 'pestaña de 8 mm arriba')
p = trap(300, 90, 110, 40, 207, tabs=True); d.dim(300, 90, 410, 90, '110', -14); d.dim(335, 297, 375, 297, '40', 16); d.dim(430, 90, 430, 297, '207', 10)
d.label(355, 360, 'Laterales ×2', 'solapas de 10 mm para pegar')
d.note = None
for i, l in enumerate(['V1 · Tolva de ~1,7 L', 'Boca 160 × 110 mm, salida 50 × 40 mm,', 'alto 200 mm.', 'Las aristas de las cuatro paredes', 'miden lo mismo (210 mm): encajan', 'solas al pegarlas.', 'Fórrala por dentro con plástico', 'alimentario.', 'Las pestañas de 8 mm apoyan en', 'los travesaños T6.']):
    d.t(520, 120 + i * 18, l, 13 if i == 0 else 11, 'start', 700 if i == 0 else 400)
SHEETS.append(('despiece-tolva', 'Despiece · tolva', 'Cuatro trapecios: dos con pestaña de apoyo arriba y dos con solapas laterales para pegarlos entre sí.', d))

# ---------- Hoja 4: piezas pequeñas ----------
d = D(820, 640); leyenda(d, 20, 22)
def pieza(x, y, w, h, nombre, sub, sc=1, dw=None, dh=None):
    d.rect(x, y, w * sc, h * sc); d.dim(x, y + h * sc, x + w * sc, y + h * sc, dw or str(w), 14); d.dim(x + w * sc, y, x + w * sc, y + h * sc, dh or str(h), 12)
    d.label(x + w * sc / 2, y + h * sc + 42, nombre, sub)
pieza(40, 60, 182, 45, 'M1 · Borde delantero', 'antena pegada por dentro')
pieza(280, 60, 174, 80, 'M2, M3 · Paredes del marco', '×2')
sc = 0.8
d.rect(520, 60, 176 * sc, 126 * sc); d.hole_rect(520 + 30 * sc, 60 + 50 * sc, 36 * sc, 26 * sc)
d.dim(520, 60 + 126 * sc, 520 + 176 * sc, 60 + 126 * sc, '176', 14); d.dim(520 + 176 * sc, 60, 520 + 176 * sc, 60 + 126 * sc, '126', 12)
d.t(520 + 48 * sc, 60 + 44 * sc, 'hueco 36 × 26', 9.5)
d.label(520 + 88 * sc, 60 + 126 * sc + 42, 'T5 · Estante del sinfín', '×2 pegadas (doble), escala 0,8')
pieza(40, 230, 176, 20, 'T6 · Travesaños', '×4 (2 dobles)')
sc = 0.6
d.rect(280, 230, 230 * sc, 125 * sc); d.dim(280, 230 + 125 * sc, 280 + 230 * sc, 230 + 125 * sc, '230', 14); d.dim(280 + 230 * sc, 230, 280 + 230 * sc, 230 + 125 * sc, '125', 12)
d.label(280 + 115 * sc, 230 + 125 * sc + 42, 'E1 · Bandeja de electrónica', '×2 pegadas, escala 0,6')
d.a(f'<circle cx="{600}" cy="{230+47}" r="{78*0.6}" fill="#c9b48e" fill-opacity="0.28" stroke="currentColor" stroke-width="1.4"/>')
d.dim(600 - 78 * 0.6, 230 + 47 + 78 * 0.6, 600 + 78 * 0.6, 230 + 47 + 78 * 0.6, 'Ø156', 14)
d.label(600, 230 + 47 + 78 * 0.6 + 42, 'E6 · Plataforma del plato', '2 discos, veta cruzada (escala 0,6)')
# rampa U
rx, ry = 40, 430
d.rect(rx, ry, 66, 95); d.fold(rx + 15, ry, rx + 15, ry + 95); d.fold(rx + 51, ry, rx + 51, ry + 95)
d.dim(rx, ry + 95, rx + 15, ry + 95, '15', 14); d.dim(rx + 15, ry + 95, rx + 51, ry + 95, '36', 14); d.dim(rx + 51, ry + 95, rx + 66, ry + 95, '15', 14); d.dim(rx + 66, ry, rx + 66, ry + 95, '95', 12)
d.label(rx + 33, ry + 95 + 42, 'V4 · Rampa', 'canal en U, forrado')
# cuña
wx, wy = 190, 440
d.poly([(wx, wy + 42), (wx + 40, wy + 42), (wx + 40, wy + 27)]); d.t(wx + 10, wy + 60, '×2 triángulos 40 × 15', 9.5)
d.rect(wx + 60, wy, 25, 42); d.dim(wx + 60, wy + 42, wx + 85, wy + 42, '25', 14); d.dim(wx + 85, wy, wx + 85, wy + 42, '42', 12)
d.label(wx + 50, wy + 95 + 32, 'T8 · Cuña del sensor (20°)', '')
# esquineras
ex, ey = 400, 430
d.rect(ex, ey, 30, 48); d.fold(ex + 15, ey, ex + 15, ey + 48); d.dim(ex, ey + 48, ex + 30, ey + 48, '30', 14); d.dim(ex + 30, ey, ex + 30, ey + 48, '48', 12)
d.label(ex + 15, ey + 95 + 32, 'Esquineras de la base', '×8: 4 en las esquinas y 4 de pilares bajo la torre')
d.rect(ex + 120, ey, 30, 105); d.fold(ex + 135, ey, ex + 135, ey + 105); d.dim(ex + 120, ey + 105, ex + 150, ey + 105, '30', 14); d.dim(ex + 150, ey, ex + 150, ey + 105, '350 (dibujada corta)', 12)
d.label(ex + 135, ey + 105 + 42, 'Esquineras de la torre', '×4, y 4 de 126 mm para el estante')
SHEETS.append(('despiece-piezas', 'Despiece · marco, estante y piezas pequeñas', 'Piezas rectangulares sueltas. Las que dicen «doble» se cortan dos veces y se pegan con la veta cruzada para que no se doblen.', d))
