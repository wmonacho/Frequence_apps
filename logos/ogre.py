"""Logo d'Ogre stellaire : un petit rat de l'espace qui grignote une planète comme un fromage.
Écrit ogre.svg, puis ogre_bg.svg et ogre_fg.svg pour l'icône Android (à passer dans rsvg-convert)."""
import math, pathlib, random, sys

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
DEFS = '''<defs>
<radialGradient id="ciel" cx=".5" cy=".62" r=".75"><stop offset="0" stop-color="#5a1f4a"/><stop offset=".45" stop-color="#2a1038"/><stop offset="1" stop-color="#0b0714"/></radialGradient>
<radialGradient id="lueur" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ff8a3c" stop-opacity=".75"/><stop offset="1" stop-color="#ff8a3c" stop-opacity="0"/></radialGradient>
<radialGradient id="poil" cx=".42" cy=".25" r=".85"><stop offset="0" stop-color="#d9cfe0"/><stop offset=".55" stop-color="#a796b4"/><stop offset="1" stop-color="#6b5a7d"/></radialGradient>
<radialGradient id="oreille" cx=".5" cy=".55" r=".6"><stop offset="0" stop-color="#ffb3b8"/><stop offset="1" stop-color="#e0727f"/></radialGradient>
<radialGradient id="planete" cx=".35" cy=".28" r=".85"><stop offset="0" stop-color="#ffe9a0"/><stop offset=".5" stop-color="#ffb938"/><stop offset="1" stop-color="#d8641c"/></radialGradient>
<linearGradient id="anneau" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5df2c0"/><stop offset=".5" stop-color="#d6fff0"/><stop offset="1" stop-color="#2fb892"/></linearGradient>
<radialGradient id="oeil" cx=".5" cy=".7" r=".7"><stop offset="0" stop-color="#5a3a78"/><stop offset=".6" stop-color="#1c1029"/><stop offset="1" stop-color="#0c0614"/></radialGradient></defs>'''

random.seed(7)
etoiles = ''.join(f'<circle cx="{random.uniform(0, 432):.0f}" cy="{random.uniform(0, 432):.0f}" r="{random.choice((1, 1.3, 1.8, 2.6))}" fill="{random.choice(("#fff", "#ffd9a8", "#bfe4ff"))}" opacity="{random.uniform(.45, 1):.2f}"/>' for _ in range(58))
fond = f'<rect width="432" height="432" fill="url(#ciel)"/><circle cx="216" cy="282" r="170" fill="url(#lueur)"/>{etoiles}'
deux = lambda f: f(-1) + f(1)   # dessine à gauche et à droite

def oreille(s):
    return (f'<circle cx="{s * 68}" cy="-74" r="42" fill="url(#poil)"/><circle cx="{s * 69}" cy="-71" r="28" fill="url(#oreille)"/>')

def oeil(s):
    x = s * 33
    return (f'<ellipse cx="{x}" cy="-24" rx="20" ry="23" fill="url(#oeil)"/><circle cx="{x - 6}" cy="-33" r="7.500" fill="#fff"/><circle cx="{x + 7}" cy="-15" r="3.600" fill="#ffcf7a"/>'
            f'<path d="M{x - s * 17} -50Q{x} -58 {x + s * 15} -51" fill="none" stroke="#5a4a6c" stroke-width="5" stroke-linecap="round"/>')

def moustaches(s):
    return ''.join(f'<path d="M{s * 34} {y}Q{s * 66} {y - 6 + k * 3} {s * 100} {y - 12 + k * 12}" fill="none" stroke="#f4eaf7" stroke-width="3" stroke-linecap="round" opacity=".9"/>' for k, y in enumerate((6, 12, 18)))

def patte(s):
    doigts = ''.join(f'<ellipse cx="{s * (37 - i * 8)}" cy="{71 + i * 7}" rx="10" ry="7" fill="#ffb3b8" stroke="#d9707e" stroke-width="2" transform="rotate({s * 24} {s * (37 - i * 8)} {71 + i * 7})"/>' for i in range(3))
    return f'<ellipse cx="{s * 52}" cy="70" rx="17" ry="20" fill="url(#poil)" transform="rotate({s * 28} {s * 52} 70)"/>{doigts}'

planete = ('<g><circle cy="82" r="50" fill="url(#planete)"/>'
           + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .85:.1f}" fill="#c25a18" opacity=".75"/><ellipse cx="{x + 1}" cy="{y + 1.500}" rx="{r * .72:.1f}" ry="{r * .55:.1f}" fill="#8e3a10" opacity=".55"/>' for x, y, r in ((-20, 84, 9), (14, 102, 11), (22, 76, 6), (-6, 116, 6)))
           + '</g>')
# l'anneau passe derrière, puis devant la planète
anneau = lambda d: f'<path d="{d}" fill="none" stroke="url(#anneau)" stroke-width="9" stroke-linecap="round" transform="rotate(-10 0 92)"/>'
museau = ('<ellipse cy="14" rx="39" ry="27" fill="#efe6f2"/><path d="M-13 30h26v14a5 5 0 0 1-5 5h-3.500a4.500 4.500 0 0 1-4.500-4a4.500 4.500 0 0 1-4.500 4H-8a5 5 0 0 1-5-5Z" fill="#fff" stroke="#b9a8c4" stroke-width="2"/>'
          '<path d="M0 8V22M-20 24Q-8 34 0 22Q8 34 20 24" fill="none" stroke="#6b5a7d" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
          '<ellipse cy="0" rx="13.500" ry="10" fill="#ff7f8f"/><ellipse cx="-4" cy="-3.500" rx="4.500" ry="2.800" fill="#fff" opacity=".8"/>')
rat = (anneau('M-76 92A76 15 0 0 1 76 92') + planete + deux(oreille)
       + '<path d="M0-88C52-88 84-56 84-16C84 26 48 44 0 44C-48 44-84 26-84-16C-84-56-52-88 0-88Z" fill="url(#poil)"/>'
       + '<path d="M-14-86Q-6-106 4-90Q12-108 18-85" fill="#c9bcd3"/>'
       + deux(lambda s: f'<ellipse cx="{s * 56}" cy="10" rx="15" ry="10" fill="#ff8fa0" opacity=".5"/>')
       + deux(oeil) + deux(moustaches) + museau + anneau('M76 92A76 15 0 0 1 -76 92') + deux(patte)
       # miettes de planète
       + '<g fill="#ffcf5a"><path d="M-62 44l7-3 2 7-7 2z"/><path d="M60 40l6 3-3 6-6-3z"/><path d="M-76 58l5 0 0 5-5 0z"/></g>')
svg = lambda x: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 432 432" width="432" height="432">{DEFS}{x}</svg>'
pose = lambda e, y=216: f'<g transform="translate(216 {y}) scale({e})">{rat}</g>'
(OUT / 'ogre.svg').write_text(svg(fond + pose(1.42, 208)))
(OUT / 'ogre_bg.svg').write_text(svg(fond))
(OUT / 'ogre_fg.svg').write_text(svg(pose(.96, 214)))
