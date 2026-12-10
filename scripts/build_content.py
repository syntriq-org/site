"""Build exact SVG infographic sources using only the Python standard library.
Public HTML is authored directly. PNG exports are committed; regenerate with
scripts/render_diagrams.sh.
"""
import html, json, textwrap
from pathlib import Path
R=Path(__file__).resolve().parent.parent
A=json.loads((R/'content/articles.json').read_text())
e=html.escape

def svg(a):
 s=['<svg xmlns="http://www.w3.org/2000/svg" width="2000" height="1300" viewBox="0 0 2000 1300"><defs><radialGradient id="bg"><stop stop-color="#133744"/><stop offset="1" stop-color="#090f1a"/></radialGradient><linearGradient id="card" x2="1" y2="1"><stop stop-color="#183844"/><stop offset="1" stop-color="#0e1a2a"/></linearGradient><linearGradient id="accent"><stop stop-color="#20bbae"/><stop offset="1" stop-color="#31c3ea"/></linearGradient><marker id="arrow" markerWidth="10" markerHeight="10" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8" fill="none" stroke="#31c3ea" stroke-width="1.4"/></marker></defs><rect width="2000" height="1300" fill="url(#bg)"/>']
 for x in range(60,2000,60):
  for y in range(50,1300,60): s.append(f'<circle cx="{x}" cy="{y}" r="1" fill="#447788" opacity=".22"/>')
 def txt(x,y,t,size=28,color='#c1d3df',weight=400):s.append(f'<text x="{x}" y="{y}" fill="{color}" font-family="DejaVu Sans,sans-serif" font-size="{size}" font-weight="{weight}">{e(t)}</text>')
 txt(100,88,'SYNTRIQ  /  '+a['category'].upper(),23,'#43d8c9',600)
 for i,line in enumerate(textwrap.wrap(a['title'],46)):txt(100,178+i*66,line,54,'#f1f8fb',600)
 txt(100,320,'Connected definitions. Visible behaviour. Inspectable evidence.',26)
 # serpentine six-stage layout, three columns, generous open space
 coords=[(100,390),(730,390),(1360,390),(1360,790),(730,790),(100,790)]
 edges=['M650 540 H710','M1280 540 H1340','M1635 690 V768','M1360 940 H1300','M730 940 H670']
 for d in edges:s.append(f'<path d="{d}" fill="none" stroke="#31c3ea" stroke-width="3" marker-end="url(#arrow)"/>')
 for i,((x,y),(title,sub)) in enumerate(zip(coords,a['nodes'])):
  s.append(f'<rect x="{x+8}" y="{y+12}" width="550" height="300" rx="24" fill="#030811" opacity=".5"/><rect x="{x}" y="{y}" width="550" height="300" rx="24" fill="url(#card)" stroke="#3b6878" stroke-width="2"/><rect x="{x+32}" y="{y+32}" width="64" height="64" rx="16" fill="#123f46" stroke="#20bbae"/>')
  txt(x+45,y+76,f'{i+1:02}',28,'#63eee0',600)
  for j,line in enumerate(textwrap.wrap(title,24)):txt(x+32,y+150+j*40,line,34,'#f1f8fb',600)
  for j,line in enumerate(textwrap.wrap(sub.replace(' · ',' / '),33)):txt(x+32,y+237+j*32,line,25)
 if a['slug'] in ('ai-with-application-context','engineering-request-to-evidence','simulate-before-you-release'):
  s.append('<path d="M100 940 H55 V540 H78" fill="none" stroke="#20bbae" stroke-width="3" stroke-dasharray="9 9" marker-end="url(#arrow)"/>')
  txt(100,1150,'FEEDBACK / Return findings to the next bounded engineering step',25,'#43d8c9')
 else:txt(100,1150,'READ AS A CONNECTED MODEL / Each layer retains its own responsibility',23,'#43d8c9')
 s.append('<path d="M100 1190 H1900" stroke="#355463"/>');txt(100,1245,'SYNTRIQ',24,'#f1f8fb',600);txt(350,1245,'Connected data. Coordinated processes.',22)
 s.append('</svg>');return ''.join(s)
for i,a in enumerate(A):
 (R/'assets/diagrams'/f'{a["slug"]}.svg').write_text(svg(a))

# Public HTML pages are authored directly; this utility only refreshes diagram sources.
