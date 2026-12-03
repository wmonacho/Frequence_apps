import random
random.seed(42)
W=432
defs='''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#140a2b"/><stop offset=".55" stop-color="#3a1257"/><stop offset=".62" stop-color="#7a1f6e"/><stop offset=".63" stop-color="#1b0b33"/><stop offset="1" stop-color="#0d0620"/></linearGradient>
<radialGradient id="haze" cx=".5" cy=".6" r=".5"><stop offset="0" stop-color="#ff5fa8" stop-opacity=".45"/><stop offset="1" stop-color="#ff5fa8" stop-opacity="0"/></radialGradient>
<linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe08a"/><stop offset=".5" stop-color="#ff9a6b"/><stop offset="1" stop-color="#ff4f9e"/></linearGradient>
<filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>
<clipPath id="sc"><rect x="0" y="0" width="432" height="200"/><rect x="0" y="206" width="432" height="14"/><rect x="0" y="228" width="432" height="11"/><rect x="0" y="247" width="432" height="8"/><rect x="0" y="263" width="432" height="5"/></clipPath>
</defs>'''
H=272  # horizon
stars=''.join(f'<circle cx="{random.uniform(10,422):.0f}" cy="{random.uniform(10,H-60):.0f}" r="{random.choice([1,1,1.4,2])}" fill="#f7e9ff" opacity="{random.uniform(.35,.9):.2f}"/>' for _ in range(46))
grid=''
for i in range(-9,10):
    grid+=f'<line x1="{216+i*14}" y1="{H}" x2="{216+i*90}" y2="432" stroke="#ff4fd8" stroke-width="2" opacity=".55"/>'
y=H; g=5
while y<432:
    grid+=f'<line x1="0" y1="{y:.1f}" x2="432" y2="{y:.1f}" stroke="#ff4fd8" stroke-width="{1.2+ (y-H)/80:.1f}" opacity=".6"/>'
    g*=1.35; y+=g
bg=f'<rect width="432" height="432" fill="url(#sky)"/><rect width="432" height="432" fill="url(#haze)"/>{stars}{grid}<line x1="0" y1="{H}" x2="432" y2="{H}" stroke="#ffb3f0" stroke-width="3"/>'
four='M152 150 L118 228 L190 228 M172 168 L172 268'
two='M224 176 Q230 146 260 146 Q294 146 294 178 Q294 202 262 226 L224 268 L300 268'
fg=f'''<circle cx="216" cy="196" r="128" fill="#ff5fa8" opacity=".35" filter="url(#soft)"/>
<circle cx="216" cy="196" r="118" fill="url(#sun)" clip-path="url(#sc)"/>
<g transform="translate(-1 0)" fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="{four} {two}" stroke="#1d0a35" stroke-width="34"/>
<path d="{four} {two}" stroke="#5ff3ff" stroke-width="15" filter="url(#glow)"/>
<path d="{four} {two}" stroke="#e8feff" stroke-width="5"/>
</g>'''
S=lambda b,f:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 432 432" width="432" height="432">{defs}<g id="bg">{b}</g><g id="fg">{f}</g></svg>'
fgs=f'<g transform="translate(216 216) scale(0.62) translate(-216 -216)">{fg}</g>'
open('logo.svg','w').write(S(bg,fg))
open('bg.svg','w').write(S(bg,''))
open('fg.svg','w').write(S('',fgs))
open('preview.svg','w').write(S(bg,fgs))
