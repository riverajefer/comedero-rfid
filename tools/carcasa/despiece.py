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

from modelo import BW, BD, PX, PY, TW, TD, TH, TX0, TX1, TY0, TY1, IX0, IX1, IY0, IY1, DX, DY, D_CUELLO_R, D_CUERPO_R, EZ, TZ, EJE_Z

SHEETS = []

# ---------- Hoja 1: base ----------
d = D(820, 680); leyenda(d, 20, 22)
ox, oy, F = 110, 100, 48
d.poly([(ox, oy - F), (ox + BW, oy - F), (ox + BW, oy), (ox + BW + F, oy), (ox + BW + F, oy + BD), (ox + BW, oy + BD), (ox + BW, oy + BD + F),
        (ox, oy + BD + F), (ox, oy + BD), (ox - F, oy + BD), (ox - F, oy), (ox, oy)])
for (x1, y1, x2, y2) in ((ox, oy, ox + BW, oy), (ox, oy + BD, ox + BW, oy + BD), (ox, oy, ox, oy + BD), (ox + BW, oy, ox + BW, oy + BD)): d.fold(x1, y1, x2, y2)
# en el dibujo, el borde delantero está abajo: y_dibujo = oy + BD - y
yd = lambda y: oy + BD - y
d.hole_c(ox + PX, yd(PY), 80)
px0, py0 = TX1 + 4, TY1 - 50
d.hole_rect(ox + px0, yd(py0 + 40), 22, 40)
d.hole_rect(ox + BW / 2 - 80, oy - F + 9, 160, 30)        # ventana en el faldón trasero
d.hole_rect(ox + BW - 30, oy - F + 18, 12, 12)            # jack
d.t(ox + BW / 2, oy + BD + F - 16, 'DELANTE', 11, weight=700)
d.t(ox + PX, yd(PY) - 20, 'Ø160 (plataforma del plato)', 10.5, weight=600)
d.t(ox + px0 - 6, yd(py0 + 40) + 14, 'cables', 9.5, 'end'); d.t(ox + px0 - 6, yd(py0 + 40) + 26, '22 × 40', 9.5, 'end')
d.t(ox + BW / 2, oy - F + 27, 'ventana 160 × 30', 9.5); d.t(ox + BW - 24, oy - F + 44, 'jack', 9.5)
# huella de la torre (para pegarla), en trazo fino
d.a(f'<rect x="{ox + TX0}" y="{yd(TY1)}" width="{TW}" height="{TD}" fill="none" stroke="#2f6fd6" stroke-width="1" stroke-dasharray="2 3"/>')
d.t(ox + BW / 2, yd(TY1) + 40, 'huella de la torre', 10, color='#2f6fd6'); d.t(ox + BW / 2, yd(TY1) + 54, f'{TW} × {TD}', 10, color='#2f6fd6')
d.dim(ox, oy + BD + F, ox + BW, oy + BD + F, str(BW), 18)
d.dim(ox - F, oy, ox - F, oy + BD, str(BD), -16)
d.dim(ox + BW, oy - F, ox + BW, oy, '48', 64)
d.dim(ox + BW, oy + BD, ox + BW, yd(PY), '95', 74)
d.dim(ox + BW, yd(TY0), ox + BW, oy + BD, str(TY0), 100)
d.dim(ox, yd(TY0), ox + TX0, yd(TY0), str(int(TX0)), 12)
d.a(f'<g stroke="#c8371e" stroke-width="1"><line x1="{ox+PX-10}" y1="{yd(PY)}" x2="{ox+PX+10}" y2="{yd(PY)}"/><line x1="{ox+PX}" y1="{yd(PY)-10}" x2="{ox+PX}" y2="{yd(PY)+10}"/><line x1="{ox+PX}" y1="{yd(PY)}" x2="{ox+BW+74}" y2="{yd(PY)}" stroke-dasharray="2 3"/></g>')
d.t(ox + PX, yd(PY) + 30, 'centrado de lado a lado', 9.5)
d.label(ox + BW / 2, oy + BD + F + 48, 'B1–B5 · Base', '1 pieza: tapa y 4 faldones; recorta los cuadrados de las esquinas')
fx, fy, sc = 560, 110, 0.75
d.rect(fx, fy, (BW - 4) * sc, (BD - 4) * sc)
d.dim(fx, fy + (BD - 4) * sc, fx + (BW - 4) * sc, fy + (BD - 4) * sc, str(BW - 4), 16)
d.dim(fx + (BW - 4) * sc, fy, fx + (BW - 4) * sc, fy + (BD - 4) * sc, str(BD - 4), 16)
d.t(fx + (BW - 4) * sc / 2, fy + 130, 'escala 0,75', 10)
d.label(fx + (BW - 4) * sc / 2, fy + (BD - 4) * sc + 50, 'B6 · Fondo de la base', '2 piezas pegadas (doble);')
d.t(fx + (BW - 4) * sc / 2, fy + (BD - 4) * sc + 80, 'va con velcro, no se pega', 10.5)
SHEETS.append(('despiece-base', 'Despiece · base', f'La base ({BW} × {BD} mm) sale de una sola pieza en cruz: el centro es la tapa y las cuatro alas, dobladas hacia abajo, son los faldones. El fondo va aparte, doble.', d))

# ---------- Hoja 2: torre ----------
segs = [('pestaña', 15), ('T1 delantera', TW), ('T4 derecha', TD), ('T2 trasera', TW), ('T3 izquierda', TD)]
W = sum(w for _, w in segs)
d = D(W + 110, 760); leyenda(d, 20, 22)
ox, oy, H, TB = 30, 70, TH, 15
d.poly([(ox, oy + 8), (ox + 15, oy), (ox + W, oy), (ox + W, oy + H + TB), (ox + 15, oy + H + TB), (ox + 15, oy + H), (ox, oy + H - 8)])
xs = [ox]
for n, w in segs: xs.append(xs[-1] + w)
for xx in xs[1:-1]: d.fold(xx, oy, xx, oy + H)
d.fold(ox + 15, oy + H, ox + W, oy + H)
for i, (n, w) in enumerate(segs):
    if i: d.t((xs[i] + xs[i + 1]) / 2, oy + 24, n, 11.5, weight=700)
x1 = xs[1]; hx = PX - 82 - TX0
d.hole_rect(x1 + hx, oy + H - 80, 164, 30); d.t(x1 + hx + 82, oy + H - 61, 'hueco 164 × 30', 10)
d.hole_c(x1 + TW / 2, oy + H - 150, 4); d.t(x1 + TW / 2, oy + H - 162, 'cable del sensor Ø8', 9.5)
d.dim(x1 + hx, oy + H - 80, x1 + hx + 164, oy + H - 80, '164', -10)
d.dim(x1 + hx + 164, oy + H - 50, x1 + hx + 164, oy + H, '50', 22)
d.dim(x1 + hx + 164, oy + H - 80, x1 + hx + 164, oy + H - 50, '30', 22)
# estante: línea de referencia en las paredes laterales
for i in (2, 4):
    d.a(f'<line x1="{xs[i]+6}" y1="{oy+H-(EZ-TZ)}" x2="{xs[i+1]-6}" y2="{oy+H-(EZ-TZ)}" stroke="#2f6fd6" stroke-width="1" stroke-dasharray="2 3"/>')
    d.t((xs[i] + xs[i + 1]) / 2, oy + H - (EZ - TZ) - 6, f'apoyo del estante a {EZ - TZ}', 9.5, color='#2f6fd6')
    d.a(f'<line x1="{xs[i]+6}" y1="{oy+H-(EZ-TZ+85+4)}" x2="{xs[i+1]-6}" y2="{oy+H-(EZ-TZ+85+4)}" stroke="#2f6fd6" stroke-width="1" stroke-dasharray="2 3"/>')
    d.t((xs[i] + xs[i + 1]) / 2, oy + H - (EZ - TZ + 85 + 4) - 6, f'apoyo del aro a {EZ - TZ + 85}', 9.5, color='#2f6fd6')
x4 = xs[2]
d.hole_c(x4 + TD - 20, oy + H - 170, 10); d.t(x4 + TD - 34, oy + H - 166, 'cables Ø20', 9.5, 'end'); d.t(x4 + TD - 34, oy + H - 152, 'a 170 de abajo', 9.5, 'end')
x2 = xs[3]; pw = 170; p0 = (TW - pw) / 2
d.cut([(x2 + p0, oy + 30), (x2 + p0, oy + 330), (x2 + p0 + pw, oy + 330), (x2 + p0 + pw, oy + 30)])
d.fold(x2 + p0, oy + 30, x2 + p0 + pw, oy + 30)
d.t(x2 + TW / 2, oy + 190, f'puerta {pw} × 300', 10.5, weight=600); d.t(x2 + TW / 2, oy + 205, '(bisagra arriba)', 9.5)
for i in range(1, 5):
    d.dim(xs[i], oy + H + TB, xs[i + 1], oy + H + TB, str(int(segs[i][1])), 18)
d.dim(ox + W, oy, ox + W, oy + H, str(TH), 16)
d.dim(ox + W, oy + H, ox + W, oy + H + TB, '15', 16)
d.t(ox + W / 2, oy + H + TB + 50, 'pestañas de 15 mm abajo: corta una V en cada doblez vertical, dóblalas hacia fuera y pégalas a la base', 10.5)
d.label(ox + W / 2, oy + H + TB + 78, 'T1–T4 · Torre', f'1 tira de {W} × {H + TB} mm; se dobla en tubo de {TW} × {TD} y se cierra con la pestaña')
cx, cy, f = 300, 620, 15
s_ = 0.5
w_, h_ = (TW + 4) * s_, (TD + 4) * s_
d.poly([(cx, cy - f), (cx + w_, cy - f), (cx + w_, cy), (cx + w_ + f, cy), (cx + w_ + f, cy + h_), (cx + w_, cy + h_), (cx + w_, cy + h_ + f), (cx, cy + h_ + f), (cx, cy + h_), (cx - f, cy + h_), (cx - f, cy), (cx, cy)])
for (a, b, c_, e) in ((cx, cy, cx + w_, cy), (cx, cy + h_, cx + w_, cy + h_), (cx, cy, cx, cy + h_), (cx + w_, cy, cx + w_, cy + h_)): d.fold(a, b, c_, e)
d.dim(cx, cy + h_ + f, cx + w_, cy + h_ + f, str(TW + 4), 14); d.dim(cx + w_ + f, cy, cx + w_ + f, cy + h_, str(TD + 4), 14)
d.t(cx + w_ + 60, cy + 20, 'T7 · Tapa de la torre (escala 0,5)', 12.5, 'start', 700)
d.t(cx + w_ + 60, cy + 36, 'faldones de 15 mm; sin agujero: el sensor de nivel va en la tapa del recipiente;', 10.5, 'start')
d.t(cx + w_ + 60, cy + 51, 'imán pegado por dentro en la esquina trasera derecha, frente al reed', 10.5, 'start')
SHEETS.append(('despiece-torre', 'Despiece · torre y su tapa', f'Las cuatro paredes de la torre ({TW} × {TD} × {TH} mm) salen de una sola tira doblada. La pared delantera lleva el hueco por donde caen el pienso y pasará la tapa del plato; la trasera, una puerta de servicio.', d))

# ---------- Hoja 3: soporte del dispensador ----------
d = D(880, 620); leyenda(d, 20, 22)
ew, ed = IX1 - IX0, IY1 - IY0
def placa(x, y, sc, r, titulo, sub, rotulo):
    d.rect(x, y, ew * sc, ed * sc)
    hx, hy = x + (DX - IX0) * sc, y + (IY1 - DY) * sc     # delante abajo
    d.hole_c(hx, hy, r * sc)
    d.dim(x, y + ed * sc, x + ew * sc, y + ed * sc, f'{ew:.0f}', 16); d.dim(x + ew * sc, y, x + ew * sc, y + ed * sc, f'{ed:.0f}', 14)
    d.dim(x, hy, hx, hy, f'{DX - IX0:.0f}', 0); d.dim(hx, y + ed * sc, hx, hy, f'{DY - IY0:.0f}', 0)
    d.t(hx, hy - 6, rotulo, 10.5, weight=600)
    d.t(x + ew * sc / 2, y + ed * sc - 8, 'DELANTE', 9.5, weight=700)
    d.label(x + ew * sc / 2, y + ed * sc + 46, titulo, sub)
placa(80, 70, 0.9, D_CUELLO_R + 2, 'T5 · Estante del dispensador', f'×2 pegadas (doble), escala 0,9; va a {EZ - TZ} mm de la base', f'Ø{2 * D_CUELLO_R + 4}')
placa(360, 70, 0.9, D_CUERPO_R + 2, 'T6 · Aro de sujeción', f'×2 pegadas (doble), escala 0,9; va a {EZ - TZ + 85} mm', f'Ø{2 * D_CUERPO_R + 4}')
for i, l in enumerate(['Los agujeros salen de medidas', 'estimadas por foto. Antes de cortar,', 'mide el cuello del recipiente justo', 'bajo el hombro y súmale 4 mm;', 'en el aro, el cuerpo + 4 mm.', 'Si el agujero del estante cae', 'muy cerca del borde, desplázalo', 'a la izquierda: el motor necesita', 'unos 125 mm entre el eje y la pared', 'derecha (acople, placa y motor).']):
    d.t(630, 90 + i * 17, l, 11, 'start')
# placa del motor
mx, my = 70, 360
d.rect(mx, my, 100, 80); d.hole_c(mx + 50, my + 40, 11.5)
for (a, b) in ((-15.5, -15.5), (15.5, -15.5), (-15.5, 15.5), (15.5, 15.5)): d.hole_c(mx + 50 + a, my + 40 + b, 1.7)
d.dim(mx, my + 80, mx + 100, my + 80, '100', 14); d.dim(mx + 100, my, mx + 100, my + 80, '80', 12)
d.t(mx + 50, my + 72, 'Ø23', 9.5)
d.label(mx + 50, my + 80 + 42, 'V6 · Placa del motor', 'MDF 3–5 mm; Ø23 a 40 del borde de arriba')
# rampa U
rx, ry = 250, 360
d.rect(rx, ry, 86, 115); d.fold(rx + 15, ry, rx + 15, ry + 115); d.fold(rx + 71, ry, rx + 71, ry + 115)
d.dim(rx, ry + 115, rx + 15, ry + 115, '15', 14); d.dim(rx + 15, ry + 115, rx + 71, ry + 115, '56', 14); d.dim(rx + 71, ry + 115, rx + 86, ry + 115, '15', 14); d.dim(rx + 86, ry, rx + 86, ry + 115, '115', 12)
d.label(rx + 43, ry + 115 + 42, 'V4 · Rampa', 'canal en U, forrado con cinta lisa')
# escuadras de apoyo
qx, qy = 430, 360
d.rect(qx, qy, 30, 100); d.fold(qx + 15, qy, qx + 15, qy + 100); d.dim(qx, qy + 100, qx + 30, qy + 100, '30', 14); d.dim(qx + 30, qy, qx + 30, qy + 100, '176 o 216', 12)
d.label(qx + 15, qy + 100 + 42, 'Esquineras de apoyo', '×4 bajo el estante y ×4 bajo el aro')
# acople
ax, ay = 640, 380
d.a(f'<circle cx="{ax}" cy="{ay+30}" r="30" fill="none" stroke="currentColor" stroke-width="1.2" stroke-dasharray="4 3"/>')
d.a(f'<circle cx="{ax}" cy="{ay+30}" r="9" fill="#c9b48e" fill-opacity="0.28" stroke="currentColor" stroke-width="1.4"/>')
d.a(f'<path d="M{ax-4} {ay+30} h8 M{ax} {ay+26} v8" stroke="currentColor" stroke-width="1.6"/>')
d.dim(ax - 9, ay + 39, ax + 9, ay + 39, 'Ø18', 14)
for i, l in enumerate(['V5 · Acople', 'Cubo de la perilla original: corta', 'las alas (trazo discontinuo) y deja', 'un cilindro de ~Ø18 × 20 mm. Por', 'un lado conserva el encaje del eje', 'de la rueda; por el otro, taladra', 'Ø5 y pégalo al eje del motor con', 'epoxi (cara plana del eje D).']):
    d.t(ax + 50 if i else ax + 50, ay + 4 + i * 16, l, 12.5 if i == 0 else 10.5, 'start', 700 if i == 0 else 400)
SHEETS.append(('despiece-dispensador', 'Despiece · soporte del dispensador', 'El recipiente del dispensador de cereal se apoya por el hombro en un estante doble con un agujero, como lo hacía en el aro de su soporte, y un segundo aro más arriba lo mantiene derecho. Debajo cuelgan la placa del motor y la rampa.', d))

# ---------- Hoja 4: piezas pequeñas ----------
d = D(820, 520); leyenda(d, 20, 22)
def pieza(x, y, w, h, nombre, sub, sc=1, dw=None, dh=None):
    d.rect(x, y, w * sc, h * sc); d.dim(x, y + h * sc, x + w * sc, y + h * sc, dw or str(w), 14); d.dim(x + w * sc, y, x + w * sc, y + h * sc, dh or str(h), 12)
    d.label(x + w * sc / 2, y + h * sc + 42, nombre, sub)
pieza(40, 60, 182, 45, 'M1 · Borde delantero', 'antena pegada por dentro')
pieza(280, 60, 174, 80, 'M2, M3 · Paredes del marco', '×2')
sc = 0.6
d.rect(520, 60, 230 * sc, 125 * sc); d.dim(520, 60 + 125 * sc, 520 + 230 * sc, 60 + 125 * sc, '230', 14); d.dim(520 + 230 * sc, 60, 520 + 230 * sc, 60 + 125 * sc, '125', 12)
d.label(520 + 115 * sc, 60 + 125 * sc + 42, 'E1 · Bandeja de electrónica', '×2 pegadas, escala 0,6')
d.a(f'<circle cx="{130}" cy="{230+47}" r="{78*0.6}" fill="#c9b48e" fill-opacity="0.28" stroke="currentColor" stroke-width="1.4"/>')
d.dim(130 - 78 * 0.6, 230 + 47 + 78 * 0.6, 130 + 78 * 0.6, 230 + 47 + 78 * 0.6, 'Ø156', 14)
d.label(130, 230 + 47 + 78 * 0.6 + 42, 'E6 · Plataforma del plato', '2 discos, veta cruzada (escala 0,6)')
wx, wy = 270, 250
d.poly([(wx, wy + 42), (wx + 40, wy + 42), (wx + 40, wy + 27)]); d.t(wx + 10, wy + 60, '×2 triángulos 40 × 15', 9.5)
d.rect(wx + 60, wy, 25, 42); d.dim(wx + 60, wy + 42, wx + 85, wy + 42, '25', 14); d.dim(wx + 85, wy, wx + 85, wy + 42, '42', 12)
d.label(wx + 50, wy + 95 + 32, 'T8 · Cuña del sensor (20°)', '')
ex, ey = 500, 240
d.rect(ex, ey, 30, 48); d.fold(ex + 15, ey, ex + 15, ey + 48); d.dim(ex, ey + 48, ex + 30, ey + 48, '30', 14); d.dim(ex + 30, ey, ex + 30, ey + 48, '48', 12)
d.label(ex + 15, ey + 95 + 32, 'Esquineras de la base', '×8: 4 en las esquinas y 4 de pilares')
d.rect(ex + 210, ey, 30, 105); d.fold(ex + 225, ey, ex + 225, ey + 105); d.dim(ex + 210, ey + 105, ex + 240, ey + 105, '30', 14); d.dim(ex + 240, ey, ex + 240, ey + 105, f'{TH} (corta)', 12)
d.label(ex + 225, ey + 105 + 42, 'Esquineras de la torre', '×4')
SHEETS.append(('despiece-piezas', 'Despiece · marco y piezas pequeñas', 'Piezas rectangulares sueltas. Las que dicen «doble» se cortan dos veces y se pegan con la veta cruzada para que no se doblen.', d))
