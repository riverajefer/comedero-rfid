# Regenera docs/planos/*.svg y docs/planos/README.md a partir de sheets.py.
# Uso: python3 tools/planos/exportar.py   (desde la raíz del repositorio)
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
import sheets
order = ['general-alimentacion', 'general-senales', 'fase-1-alimentacion', 'fase-1-interfaz', 'fase-2-rfid',
         'fase-3-bascula', 'fase-4-i2c', 'fase-5-dispensado', 'fase-7-tapa']
D = {sid: (t, c, s) for sid, t, c, s in sheets.sheets}
out = os.path.join(here, '..', '..', 'docs', 'planos')
os.makedirs(out, exist_ok=True)
md = ['# Planos eléctricos', '',
      'Esquemas del prototipo, con el mismo mapa de pines que la [guía de montaje](../guia/README.md) y el firmware ([pines.h](../../firmware/include/pines.h)).', '',
      '**Colores de los cables:** rojo +12V · naranja +5V · naranja oscuro +5V_RF (solo lector) · amarillo +3V3 · negro GND · azul señales · verde bus I²C · morado motores. Los cables que se cruzan sin punto no se tocan; un punto es una unión. El símbolo de tierra (tres rayas) es una conexión a GND.', '',
      'Los SVG se generan con `python3 tools/planos/exportar.py`: para cambiar un plano, edita `tools/planos/sheets.py` y vuelve a ejecutarlo.', '']
for sid in order:
    t, c, s = D[sid]
    svg = s.svg(t).replace('style="max-width:100%;height:auto;color:#141210">',
                           f'style="max-width:100%;height:auto;color:#141210"><rect width="{s.w}" height="{s.h}" fill="#ffffff"/>', 1)
    open(os.path.join(out, sid + '.svg'), 'w').write(svg)
    md += [f'## {t}', '', f'![{t}]({sid}.svg)', '', c, '']
open(os.path.join(out, 'README.md'), 'w').write('\n'.join(md))
print('Planos exportados en docs/planos/')
