# Genera docs/carcasa/: planos de despiece en SVG y el visor 3D (visor-3d.html).
# Uso: python3 tools/carcasa/exportar.py   (desde la raíz del repositorio)
import os, sys, json
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
import modelo, despiece

THREE = 'https://cdn.jsdelivr.net/npm/three@0.149.0/build/three.min.js'
CSS = '''
.v3d{background:var(--panel,#fff);border:1px solid var(--rule,#cfcac2);padding:10px}
.v3d-bar{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-bottom:8px}
.v3d-bar button,.v3d-chip{font:inherit;font-size:14px;min-height:40px;padding:0 12px;border:1px solid currentColor;background:transparent;color:inherit;cursor:pointer}
.v3d-chip[aria-pressed=true]{background:var(--ink,#141210);color:var(--bg,#fff);border-color:var(--ink,#141210)}
.v3d-bar label{display:flex;align-items:center;gap:8px;font-size:14px;margin-left:auto}
.v3d-exp{width:140px;accent-color:#c8371e}
.v3d-grupos{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px}
.v3d-canvas{display:block;width:100%;height:clamp(340px,58vh,620px);touch-action:none;cursor:grab;background:linear-gradient(#f3f1ed,#e3dfd8)}
.v3d-info{margin:8px 0 0;font-size:14px;min-height:22px}
@media(prefers-color-scheme:dark){.v3d-canvas{background:linear-gradient(#2a2622,#1d1a17)}}
'''
def markup(uid):
    return f'''<div class="v3d" id="{uid}">
<div class="v3d-bar"><button type="button" data-exp="0">Armado</button><button type="button" data-exp="1">Despiece</button>
<button type="button" data-vista="iso">3/4</button><button type="button" data-vista="frente">Frente</button><button type="button" data-vista="lado">Lado</button><button type="button" data-vista="arriba">Arriba</button>
<label>Separación <input class="v3d-exp" type="range" min="0" max="150" value="100" aria-label="Separación del despiece"></label></div>
<div class="v3d-grupos" role="group" aria-label="Grupos de piezas"></div>
<canvas class="v3d-canvas" aria-label="Vista 3D del despiece de la carcasa: arrastra para girar, rueda o pellizco para acercar"></canvas>
<p class="v3d-info">Toca una pieza para ver su nombre y sus medidas. Arrastra para girar; rueda o pellizco para acercar.</p></div>'''
def script(uid):
    js = open(os.path.join(here, 'visor.js')).read()
    return f'<script>{js}\n(function(){{const go=()=>montarVisor(document.getElementById("{uid}"),{json.dumps(modelo.P, ensure_ascii=False)},{json.dumps(modelo.GRUPOS, ensure_ascii=False)});if(window.THREE)go();else window.addEventListener("load",go);}})();</script>'

if __name__ == '__main__':
    out = os.path.join(here, '..', '..', 'docs', 'carcasa'); os.makedirs(out, exist_ok=True)
    for sid, t, c, d in despiece.SHEETS:
        open(os.path.join(out, sid + '.svg'), 'w').write(d.svg(t, True))
    page = f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Carcasa del comedero: despiece 3D</title><style>
:root{{color-scheme:light dark;--bg:light-dark(#e7e4df,#171513);--ink:light-dark(#141210,#ece8e2);--panel:light-dark(#fff,#211e1b);--rule:light-dark(#cfcac2,#3a3531)}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,sans-serif}}main{{max-width:1100px;margin:auto;padding:20px 16px}}h1{{font-size:30px;margin:0 0 6px}}p{{max-width:70ch}}{CSS}</style>
<script src="{THREE}"></script></head><body><main><h1>Carcasa de cartón: despiece 3D</h1>
<p>Modelo de la carcasa del prototipo con las medidas de los planos de despiece. Arrastra para girar, usa la rueda o el pellizco para acercar y toca una pieza para ver sus medidas. Guía completa en <a href="../guia/fase-2.md">docs/guia/fase-2.md</a>.</p>
{markup("v3d")}</main>{script("v3d")}</body></html>'''
    open(os.path.join(out, 'visor-3d.html'), 'w').write(page)
    print('Carcasa exportada en docs/carcasa/')
