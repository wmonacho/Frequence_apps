"""Logo de Fréquence 2027 : une cocarde brouillée par une onde radio, un 27 dont le 7 est un éclair.
Écrit f2027.svg, puis f2027_bg.svg et f2027_fg.svg pour l'icône Android (à passer dans rsvg-convert)."""
import math, sys, pathlib

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
BLEU, BLANC, ROUGE, NUIT, JAUNE = '#1a22ff', '#ffffff', '#ff1f3d', '#0a0a2e', '#ffe100'
C = 216

# Cocarde : bleu au centre, blanc, rouge, découpée en bandes décalées comme un signal.
def cocarde(e=1):
    anneaux = [(196 * e, BLANC), (152 * e, BLEU)]
    disque = ''.join(f'<circle cx="{C}" cy="{C}" r="{r}" fill="{f}"/>' for r, f in anneaux)
    bandes, y, i = '', 0, 0
    hauteurs = [26, 14, 32, 18, 24, 12, 30, 20, 16, 28, 14, 34, 18, 24, 12, 30, 22, 16, 26, 20]
    while y < 432:
        h = hauteurs[i % len(hauteurs)]
        # Forte amplitude en haut et en bas, presque nulle derrière les chiffres.
        d = abs((y + h / 2 - C) / C)
        dx = math.sin(i * 2.15) * (8 + 50 * d ** 1.3) * e
        bandes += f'<clipPath id="b{i}"><rect x="-80" y="{y}" width="592" height="{h}" shape-rendering="crispEdges"/></clipPath>'
        bandes += f'<g clip-path="url(#b{i})"><g transform="translate({dx:.1f} 0)">{disque}</g></g>'
        y += h; i += 1
    return f'<rect width="432" height="432" fill="{ROUGE}"/>{bandes}'

DEUX = 'M96 176 C96 122 126 98 160 98 C198 98 222 124 222 160 C222 190 208 210 186 232 L156 264 L224 264 L224 314 L90 314 L90 268 L150 204 C166 187 172 176 172 163 C172 152 167 145 159 145 C149 145 144 154 144 176 Z'
SEPT = 'M232 98 L352 98 L304 190 L346 190 L238 338 L268 238 L226 238 L270 146 L232 146 Z'

def chiffres():
    ombre = ''.join(f'<path d="{DEUX} {SEPT}" transform="translate({k} {k})"/>' for k in range(1, 17))
    return (f'<g transform="rotate(-6 216 216) translate(-7 -4)">'
            f'<g fill="{NUIT}" stroke="{NUIT}" stroke-width="12" stroke-linejoin="round">{ombre}<path d="{DEUX} {SEPT}"/></g>'
            f'<path d="{DEUX}" fill="{BLANC}"/><path d="{SEPT}" fill="{JAUNE}"/></g>')

def svg(contenu):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 432 432" width="432" height="432">{contenu}</svg>'

def reduit(contenu, e):
    return f'<g transform="translate({C} {C}) scale({e}) translate({-C} {-C})">{contenu}</g>'

(OUT / 'f2027.svg').write_text(svg(cocarde() + chiffres()))
# Zone visible du masque Android : la cocarde et le motif sont réduits pour y tenir.
(OUT / 'f2027_bg.svg').write_text(svg(cocarde(.66)))
(OUT / 'f2027_fg.svg').write_text(svg(reduit(chiffres(), .72)))
