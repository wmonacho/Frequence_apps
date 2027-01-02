"""Logo d'Ogre stellaire : Ratounet, le héros du jeu, grignote une planète.
Doudou rat au long museau, capuche de laine verte, créole dorée et bandana rouge.
Écrit ogre.svg et ratounet.svg (le personnage seul, fond transparent), puis ogre_bg.svg et ogre_fg.svg
pour l'icône Android (à passer dans rsvg-convert)."""
import math, pathlib, random, sys

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
DEFS = '''<defs>
<radialGradient id="ciel" cx=".42" cy=".6" r=".8"><stop offset="0" stop-color="#6a2450"/><stop offset=".42" stop-color="#2c123e"/><stop offset="1" stop-color="#0a0716"/></radialGradient>
<radialGradient id="lueur"><stop offset="0" stop-color="#ff9a44" stop-opacity=".8"/><stop offset="1" stop-color="#ff9a44" stop-opacity="0"/></radialGradient>
<linearGradient id="velours" x1=".3" y1="0" x2=".55" y2="1"><stop offset="0" stop-color="#f4e8d0"/><stop offset=".5" stop-color="#d9c6a4"/><stop offset="1" stop-color="#a88f6c"/></linearGradient>
<linearGradient id="corps" x1=".2" y1="0" x2=".8" y2="1"><stop offset="0" stop-color="#e2cfa9"/><stop offset=".55" stop-color="#cdb287"/><stop offset="1" stop-color="#93764e"/></linearGradient>
<linearGradient id="laine" x1=".2" y1="0" x2=".7" y2="1"><stop offset="0" stop-color="#b4dcc0"/><stop offset=".5" stop-color="#7fb094"/><stop offset="1" stop-color="#4c7a66"/></linearGradient>
<linearGradient id="rouge" x1="0" y1="0" x2=".4" y2="1"><stop offset="0" stop-color="#ff6a4a"/><stop offset="1" stop-color="#c9200f"/></linearGradient>
<linearGradient id="or" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff0b8"/><stop offset=".5" stop-color="#f0a83a"/><stop offset="1" stop-color="#a85a14"/></linearGradient>
<radialGradient id="planete" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#ffeaa0"/><stop offset=".5" stop-color="#ffb534"/><stop offset="1" stop-color="#d4581a"/></radialGradient>
<linearGradient id="anneau"><stop offset="0" stop-color="#4fe0b4"/><stop offset=".5" stop-color="#dcfff2"/><stop offset="1" stop-color="#2aa884"/></linearGradient>
<mask id="croque"><rect x="-100" y="200" width="700" height="700" fill="#fff"/><g fill="#000"><circle cx="128" cy="446" r="40"/><circle cx="182" cy="428" r="44"/><circle cx="238" cy="440" r="38"/></g></mask></defs>'''
BRUN = '#4a271d'
random.seed(11)

def courbe(P, ferme=True):
    """Courbe lisse (Catmull-Rom) passant par les points."""
    n = len(P); d = f'M{P[0][0]} {P[0][1]}'
    for i in range(n if ferme else n - 1):
        a, b, c, e = P[(i - 1) % n], P[i], P[(i + 1) % n], P[(i + 2) % n]
        d += f'C{b[0] + (c[0] - a[0]) / 6:.1f} {b[1] + (c[1] - a[1]) / 6:.1f} {c[0] - (e[0] - b[0]) / 6:.1f} {c[1] - (e[1] - b[1]) / 6:.1f} {c[0]} {c[1]}'
    return d + ('Z' if ferme else '')

def poils(P, n, lg, couleurs, dedans=0):
    """Brins de laine : courts traits posés sur le bord, puis à l'intérieur."""
    cx, cy = sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P); s = ''
    for k in range(n + dedans):
        i = random.randrange(len(P)); a, b = P[i], P[(i + 1) % len(P)]; t = random.random()
        x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        if k >= n: f = random.uniform(.1, .92); x, y = cx + (x - cx) * f, cy + (y - cy) * f
        g = math.atan2(y - cy, x - cx) + random.uniform(-.9, .9); l = lg * random.uniform(.5, 1.2) * (1 if k < n else .8)
        s += f'<path d="M{x:.0f} {y:.0f}q{math.cos(g) * l * .6 + 3:.0f} {math.sin(g) * l * .6 - 3:.0f} {math.cos(g) * l:.0f} {math.sin(g) * l:.0f}" stroke="{random.choice(couleurs)}"/>'
    return f'<g fill="none" stroke-width="5" stroke-linecap="round" opacity=".85">{s}</g>'

VERTS = ('#c4e8cf', '#a3cfb3', '#7fb094', '#5f9079')
museau = [(46, 236), (82, 200), (160, 168), (280, 134), (400, 112), (485, 130), (538, 190), (558, 275), (552, 345), (490, 384), (400, 412), (310, 404), (210, 372), (120, 322), (68, 278)]
capuche = [(456, 100), (520, 112), (610, 104), (700, 88), (752, 130), (738, 190), (716, 240), (704, 306), (640, 346), (570, 346), (540, 262), (512, 172), (474, 132)]
cape = [(560, 360), (640, 320), (700, 236), (775, 240), (826, 300), (828, 400), (800, 496), (735, 536), (650, 566), (570, 580), (505, 572), (470, 528), (424, 476), (470, 420)]
corps = [(800, 290), (868, 380), (862, 520), (790, 650), (660, 726), (540, 742), (452, 700), (420, 610), (440, 520), (600, 400)]
main = [(372, 522), (396, 488), (446, 486), (504, 518), (512, 566), (482, 606), (424, 606), (384, 578)]

couture = lambda d, c='#8f7551', w=4: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="11 10"/>'
oreille_arriere = '<path d="M530 118C500 52 548 14 590 28C640 44 636 108 606 128" fill="url(#velours)"/><path d="M560 112C548 78 566 60 584 70C598 80 592 100 584 112" fill="#8a6f52"/>'
oreille_avant = '<g transform="rotate(9 626 200)"><ellipse cx="626" cy="196" rx="35" ry="82" fill="url(#velours)"/><ellipse cx="632" cy="206" rx="15" ry="54" fill="#a5855f" opacity=".75"/></g>'
creole = '<circle cx="636" cy="258" r="56" fill="none" stroke="#6b3a10" stroke-width="17"/><circle cx="636" cy="258" r="56" fill="none" stroke="url(#or)" stroke-width="12"/>'
# oeil brodé au fil brun
oeil = (f'<g transform="rotate(8 458 246)"><rect x="412" y="200" width="92" height="94" rx="34" fill="#7b5440"/>'
        + ''.join(f'<path d="M{424 + i * 17} {214 + (i % 2) * 5}v{66 - (i % 2) * 8}" stroke="{BRUN}" stroke-width="10" stroke-linecap="round"/>' for i in range(5))
        + f'<path d="M426 246h66" stroke="{BRUN}" stroke-width="9" stroke-linecap="round"/><rect x="412" y="200" width="92" height="94" rx="34" fill="none" stroke="{BRUN}" stroke-width="17"/><path d="M440 212l7 15 15 7-15 7-7 15-7-15-15-7 15-7z" fill="#fff6dc"/></g>')
nez = (f'<path d="M40 240C40 206 74 194 92 210C100 236 92 268 74 280C54 276 42 262 40 240Z" fill="{BRUN}"/><path d="M58 222q12-10 20-4" stroke="#a87a62" stroke-width="7" fill="none" stroke-linecap="round"/>'
       f'<path d="M50 214q-26-4-30-22M44 236q-26 4-34-6M50 262q-20 10-30 6M118 326c-10 22 4 34 16 24c10-10-4-22-16-10M132 346q12 8 26 2" fill="none" stroke="{BRUN}" stroke-width="7" stroke-linecap="round"/>')
bandana = ('<path d="M700 292C640 356 540 404 408 424L424 466C556 454 660 408 712 330Z" fill="url(#rouge)"/><path d="M690 312C630 366 540 412 424 432L430 454C550 442 646 400 702 336Z" fill="#f2dfae"/>'
           + ''.join(f'<path d="M{x} {y}q10-14 22-5q7 11-7 15q-10 0-8-9" fill="none" stroke="#c4381f" stroke-width="5" stroke-linecap="round"/>' for x, y in ((470, 436), (522, 424), (574, 405), (622, 381), (662, 352)))
           + '<path d="M412 420L268 398C262 430 274 466 296 482L410 448Z" fill="url(#rouge)"/><path d="M414 440L308 486L336 532L424 456Z" fill="#e2351c"/><ellipse cx="416" cy="438" rx="25" ry="28" fill="url(#rouge)"/><path d="M404 424q14 12 8 32M290 412q50 8 108 14" fill="none" stroke="#9c1508" stroke-width="5" stroke-linecap="round"/>')
pattes = ('<path d="M470 690C444 740 448 782 470 806C502 828 560 792 604 738Z" fill="url(#corps)"/><path d="M446 790C430 820 440 856 462 872C474 880 484 872 486 858C500 868 514 858 512 842C530 838 530 816 514 806Z" fill="#eadbb0"/>')
doigts = f'<path d="{courbe(main)}" fill="#f2e4bd" stroke="#b79f70" stroke-width="5"/><path d="M384 536q22 6 34-4M386 562q22 4 36-6" fill="none" stroke="#b79f70" stroke-width="6" stroke-linecap="round"/>'
PX, PY, PR = 212, 566, 142
anneau = lambda d: f'<path d="{d}" fill="none" stroke="url(#anneau)" stroke-width="24" stroke-linecap="round" transform="rotate(-14 {PX} {PY + 20})"/>'
planete = (f'<g mask="url(#croque)"><circle cx="{PX}" cy="{PY}" r="{PR}" fill="url(#planete)"/>'
           + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .86:.0f}" fill="#c4571a"/><ellipse cx="{x + 3}" cy="{y + 4}" rx="{r * .74:.0f}" ry="{r * .6:.0f}" fill="#8a3410"/>' for x, y, r in ((140, 560, 24), (270, 524, 20), (196, 640, 30), (286, 634, 16), (202, 516, 11)))
           + '</g>')
miettes = '<g fill="#ffcf5a"><path d="M96 398l20-8 8 18-18 10z"/><path d="M204 400l16 6-6 16-16-6z"/><path d="M52 440l14-2 2 14-14 2z"/><path d="M262 418l10 8-8 10-10-8z"/></g>'
rat = (pattes + f'<path d="{courbe(corps)}" fill="url(#corps)"/>' + couture('M838 420C836 540 760 640 640 690')
       + poils(cape, 150, 26, VERTS) + f'<path d="{courbe(cape)}" fill="url(#laine)"/>' + poils(cape, 0, 26, VERTS, 110)
       + oreille_arriere + poils(capuche, 130, 24, VERTS) + f'<path d="{courbe(capuche)}" fill="url(#laine)"/>' + poils(capuche, 0, 24, VERTS, 70)
       + '<path d="M430 380L560 300L690 290L640 360L520 430L420 440Z" fill="#7d6546"/>'
       + bandana + f'<path d="{courbe(museau)}" fill="url(#velours)"/>' + couture('M120 196C220 156 320 130 420 124', '#b39a72') + '<path d="M500 372Q520 330 548 322" fill="none" stroke="#a08560" stroke-width="8" stroke-linecap="round"/><ellipse cx="404" cy="330" rx="40" ry="24" fill="#f08a7a" opacity=".38"/>'
       + oeil + nez + oreille_avant + creole)
repas = (anneau(f'M{PX - 206} {PY + 20}A206 46 0 0 1 {PX + 206} {PY + 20}') + planete + anneau(f'M{PX + 206} {PY + 20}A206 46 0 0 1 {PX - 206} {PY + 20}'))
scene = repas + rat + doigts + miettes

etoiles = ''.join(f'<circle cx="{random.uniform(0, 432):.0f}" cy="{random.uniform(0, 432):.0f}" r="{random.choice((1, 1.3, 1.8, 2.6))}" fill="{random.choice(("#fff", "#ffd9a8", "#bfe4ff"))}" opacity="{random.uniform(.45, 1):.2f}"/>' for _ in range(62))
fond = f'<rect width="432" height="432" fill="url(#ciel)"/><circle cx="165" cy="265" r="150" fill="url(#lueur)"/>{etoiles}'
svg = lambda x, v='0 0 432 432': f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{v}" width="432" height="432">{DEFS}{x}</svg>'
pose = lambda e, x=432, y=424: f'<g transform="translate(216 216) scale({e}) translate({-x} {-y})">{scene}</g>'
(OUT / 'ogre.svg').write_text(svg(fond + pose(.415, 436, 448)))
(OUT / 'ratounet.svg').write_text(svg(rat + doigts, '-10 0 900 900'))
(OUT / 'ogre_bg.svg').write_text(svg(fond))
(OUT / 'ogre_fg.svg').write_text(svg(pose(.285, 428, 425)))
