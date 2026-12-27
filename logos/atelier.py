"""Logo d'Atelier IT : une baie de serveurs dont la face avant affiche « IT » et un curseur de terminal.
Écrit atelier.svg, puis atelier_bg.svg et atelier_fg.svg pour l'icône Android (à passer dans rsvg-convert)."""
import pathlib, sys

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
NUIT, ALU, CLAIR, JOINT, FENTE, ORANGE = '#111214', '#d4d7dc', '#eef0f2', '#8b9098', '#5b6068', '#ff4f00'
C = 216

# Fond : trois tiroirs de serveur en aluminium, avec aérations et voyants en haut et en bas.
def baie():
    s = f'<rect width="432" height="432" fill="{JOINT}"/>'
    for y, h in ((-20, 146), (131, 170), (306, 146)):
        s += f'<rect x="-20" y="{y}" width="472" height="{h}" fill="{ALU}"/><rect x="-20" y="{y}" width="472" height="4" fill="{CLAIR}"/>'
    for y in (92, 322):
        s += ''.join(f'<rect x="{x}" y="{y}" width="9" height="20" rx="4.5" fill="{FENTE}"/>' for x in range(146, 250, 17))
        s += f'<circle cx="272" cy="{y + 10}" r="8" fill="{ORANGE}"/>'
    return s

# Motif : I, T et curseur, en lettres d'atelier découpées à angle droit.
def motif():
    I = 'M92 122 H168 V158 H150 V246 H168 V282 H92 V246 H110 V158 H92 Z'
    T = 'M186 122 H310 V162 H268 V282 H228 V162 H186 Z'
    ombre = ''.join(f'<path d="{I} {T}" transform="translate({k} {k})"/>' for k in range(1, 6))
    return (f'<g transform="translate(-4 14)"><g fill="{CLAIR}">{ombre}</g><path d="{I} {T}" fill="{NUIT}"/>'
            f'<rect x="290" y="250" width="58" height="32" fill="{ORANGE}"/></g>')

svg = lambda x: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 432 432" width="432" height="432">{x}</svg>'
reduit = lambda x, e: f'<g transform="translate({C} {C}) scale({e}) translate({-C} {-C})">{x}</g>'
(OUT / 'atelier.svg').write_text(svg(baie() + reduit(motif(), 1.18)))
(OUT / 'atelier_bg.svg').write_text(svg(baie()))
(OUT / 'atelier_fg.svg').write_text(svg(reduit(motif(), .8)))
