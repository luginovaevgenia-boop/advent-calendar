"""Package the approved painted tree with precisely aligned animated lamp halos."""
from pathlib import Path
import base64
from lxml import etree as E
root=Path(__file__).parent
painting=(root/'assets/hero-tree.webp').read_bytes()
points=[(584.7,385.4),(522.8,473.7),(462.7,511.2),(442.8,626.5),(510.4,659.8),(589.8,676.7),(719.1,774.9),(644.1,823.3),(429.5,857.9),(352.3,892.5),(243.7,947.5),(386.5,1035.6),(484.2,1068.3),(694.8,1076.1),(593.8,1084.3),(696.8,1163.2),(626.4,1202.3),(371.7,1240.9),(266.1,1259.4)]
ns='http://www.w3.org/2000/svg'
def el(tag,**attrs):return E.Element('{'+ns+'}'+tag,**{k:str(v) for k,v in attrs.items()})
r=el('svg',xmlns=ns,viewBox='0 110 1024 1320');defs=el('defs');grad=el('radialGradient',id='painted-lamp-halo')
grad.extend([el('stop',offset='0',**{'stop-color':'#fff6c9','stop-opacity':'.95'}),el('stop',offset='.3',**{'stop-color':'#ffe9a7','stop-opacity':'.65'}),el('stop',offset='1',**{'stop-color':'#f9d68c','stop-opacity':'0'})]);defs.append(grad);r.append(defs)
style=el('style');style.text='.painted-lamp{opacity:.6;animation:painted-warmth var(--duration,4.5s) ease-in-out var(--delay,0s) infinite alternate}@keyframes painted-warmth{0%,15%{opacity:.12}80%,100%{opacity:.95}}@media(prefers-reduced-motion:reduce){.painted-lamp{animation:none;opacity:.65}}';r.append(style)
r.append(el('image',x=0,y=0,width=1024,height=1536,href='data:image/webp;base64,'+base64.b64encode(painting).decode()))
for i,(x,y) in enumerate(points):
 g=el('g',**{'class':'painted-lamp','style':f'--duration:{3.8+i%5*.5}s;--delay:-{i*.71:.2f}s'});g.extend([el('circle',cx=x,cy=y,r=34,fill='url(#painted-lamp-halo)'),el('circle',cx=x,cy=y,r=9,fill='#fff2be'),el('circle',cx=x-1,cy=y-1,r=3.5,fill='#fffbea')]);r.append(g)
(root/'assets/hero-tree.svg').write_bytes(E.tostring(r))
