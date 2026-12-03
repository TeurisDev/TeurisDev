"""Genera los banners SVG (claro y oscuro) de los README.

Uso:
    python generar_banner.py <carpeta_destino> "<Título>" "<línea que se escribe sola>"

Crea <carpeta_destino>/banner-light.svg y banner-dark.svg. En el README:

    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
      <img src="assets/banner-light.svg" width="100%" alt="...">
    </picture>
"""
import os
import sys
from html import escape

W, H = 1200, 260
X0 = 64          # margen izquierdo
LINE_Y = 190
FONT = 26        # tamaño de la línea de terminal
TYPE_S = 3.2     # segundos de tecleo

THEMES = {
    'dark':  dict(bg='#0f1726', ink='#e6ebf2', muted='#a3aec3', accent='#e0a040'),
    'light': dict(bg='#eef1f4', ink='#172033', muted='#55607a', accent='#a86400'),
}


def svg(theme, title, line):
    c = THEMES[theme]
    n = len(line)
    tx = X0 + 34                                   # el texto empieza tras el prompt ">"
    char = min(15.6, (W - X0 - tx) / n)            # ancho de carácter forzado con textLength
    tw = round(char * n, 1)
    t, l = escape(title), escape(line)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{t}. {l}">
  <title>{t}: {l}</title>
  <style>
    .name {{ font: 800 76px "Segoe UI", "Helvetica Neue", Arial, sans-serif; letter-spacing: -1.5px; fill: {c['ink']}; }}
    .term {{ font: 500 {FONT}px "Cascadia Mono", Consolas, "SFMono-Regular", "Liberation Mono", monospace; fill: {c['muted']}; }}
    .prompt {{ font: 700 {FONT}px "Cascadia Mono", Consolas, "SFMono-Regular", "Liberation Mono", monospace; fill: {c['accent']}; }}
    .cover {{ animation: type {TYPE_S}s steps({n}, end) .6s both; }}
    .cursor {{ animation: blink 1s steps(1, end) infinite; }}
    @keyframes type {{ from {{ transform: translateX(0); }} to {{ transform: translateX({tw}px); }} }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{
      .cover {{ animation: none; transform: translateX({tw}px); }}
      .cursor {{ animation: none; }}
    }}
  </style>
  <rect width="{W}" height="{H}" rx="14" fill="{c['bg']}"/>
  <rect x="{X0}" y="{H - 40}" width="72" height="4" fill="{c['accent']}"/>
  <text class="name" x="{X0}" y="122">{t}</text>
  <text class="prompt" x="{X0}" y="{LINE_Y}">&gt;</text>
  <text class="term" x="{tx}" y="{LINE_Y}" textLength="{tw}" lengthAdjust="spacing">{l}</text>
  <g class="cover">
    <rect x="{tx}" y="{LINE_Y - FONT}" width="{tw + 40}" height="{FONT + 12}" fill="{c['bg']}"/>
    <rect class="cursor" x="{tx + 2}" y="{LINE_Y - FONT + 4}" width="{round(char - 2, 1)}" height="{FONT}" fill="{c['accent']}"/>
  </g>
</svg>
'''


def pie(theme, texto):
    """Franja fina para cerrar el README, con el mismo estilo que el banner."""
    c = THEMES[theme]
    h = 96
    t = escape(texto)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{t}">
  <title>{t}</title>
  <style>
    .t {{ font: 700 30px "Segoe UI", "Helvetica Neue", Arial, sans-serif; fill: {c['ink']}; }}
    .p {{ font: 700 30px "Cascadia Mono", Consolas, "SFMono-Regular", "Liberation Mono", monospace; fill: {c['accent']}; }}
  </style>
  <rect width="{W}" height="{h}" rx="14" fill="{c['bg']}"/>
  <text class="p" x="{X0}" y="58">&gt;</text>
  <text class="t" x="{X0 + 34}" y="58">{t}</text>
  <rect x="{W - X0 - 72}" y="46" width="72" height="4" fill="{c['accent']}"/>
</svg>
'''


if __name__ == '__main__':
    # python generar_banner.py <carpeta> "<Título>" "<línea>"   → banner-light/dark.svg
    # python generar_banner.py <carpeta> --pie "<texto>"        → pie-light/dark.svg
    out, title, line = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    for theme in THEMES:
        nombre, contenido = (f'pie-{theme}.svg', pie(theme, line)) if title == '--pie' \
            else (f'banner-{theme}.svg', svg(theme, title, line))
        with open(os.path.join(out, nombre), 'w', encoding='utf-8') as f:
            f.write(contenido)
    print('ok', len(line), 'caracteres')
