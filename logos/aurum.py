"""Logo d'Aurum : trois jauges de budget en orbite autour d'une pièce d'or, sur graphite.
Écrit aurum.svg, puis aurum_bg.svg et aurum_fg.svg pour l'icône Android (à passer dans rsvg-convert)."""
import math, pathlib, sys

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
DEFS = '''<defs><radialGradient id="bg" cx=".3" cy=".15" r="1.1"><stop offset="0" stop-color="#2b2a33"/><stop offset=".55" stop-color="#14131a"/><stop offset="1" stop-color="#09090d"/></radialGradient>
<linearGradient id="or" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff3cf"/><stop offset=".45" stop-color="#e9c77b"/><stop offset="1" stop-color="#a8752b"/></linearGradient>
<linearGradient id="bronze" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#8c5d22"/><stop offset="1" stop-color="#f4d998"/></linearGradient></defs>'''

def arc(r, a, b, w, c, o=1):
    p = lambda t: (512 + r * math.sin(math.radians(t)), 512 - r * math.cos(math.radians(t)))
    (x, y), (X, Y) = p(a), p(b)
    return f'<path d="M{x:.1f} {y:.1f}A{r} {r} 0 {int(b - a > 180)} 1 {X:.1f} {Y:.1f}" fill="none" stroke="{c}" stroke-opacity="{o}" stroke-width="{w}" stroke-linecap="round"/>'

motif = (''.join(arc(r, 0, 359.9, 54, '#ffffff', .07) for r in (300, 216)) + arc(300, -18, 232, 54, 'url(#or)') + arc(216, 62, 300, 54, 'url(#bronze)')
         + '<circle cx="512" cy="512" r="112" fill="url(#or)"/><path d="M512 400a112 112 0 0 1 0 224a150 150 0 0 0 0-224Z" fill="#6e4716" opacity=".45"/>')
fond = '<rect width="1024" height="1024" fill="url(#bg)"/>'
svg = lambda x: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="432" height="432">{DEFS}{x}</svg>'
reduit = lambda x, e: f'<g transform="translate(512 512) scale({e}) translate(-512 -512)">{x}</g>'
(OUT / 'aurum.svg').write_text(svg(fond + motif))
(OUT / 'aurum_bg.svg').write_text(svg(fond))
(OUT / 'aurum_fg.svg').write_text(svg(reduit(motif, .84)))
