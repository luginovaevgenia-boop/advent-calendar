from pathlib import Path
import math,xml.etree.ElementTree as ET
p=Path(__file__).parent
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 260"><defs><radialGradient id="red"><stop stop-color="#fbe0bf"/><stop offset=".6" stop-color="#d78880"/><stop offset="1" stop-color="#a4423d"/></radialGradient><radialGradient id="gold"><stop stop-color="#fff9dc"/><stop offset=".65" stop-color="#f3d493"/><stop offset="1" stop-color="#c6a060"/></radialGradient><radialGradient id="sage"><stop stop-color="#e5e5c1"/><stop offset="1" stop-color="#85957b"/></radialGradient></defs>']
def y(x):return 75+35*math.sin(2*math.pi*x/1200)
wire='M'+' L'.join(f'{x} {y(x):.2f}' for x in range(0,1201,10));svg.append(f'<path d="{wire}" fill="none" stroke="#45543b" stroke-width="5" stroke-linejoin="round"/>')
bounds=[]
for i in range(13):
 x=65+i*(1070/12);yy=y(x);angle=[-12,9,-7,12,-9,5,10,-8,7,-11,8,-6,10][i];r=math.radians(angle)
 # Conservative painted geometry envelope includes connector, socket and full glass tip.
 corners=[(x+xx*math.cos(r)-zz*math.sin(r),yy+xx*math.sin(r)+zz*math.cos(r)) for xx in [-34,34] for zz in [-2,110]]
 assert all(0<a<1200 and 0<b<260 for a,b in corners),(i,corners)
 svg.append(f'<g class="bulb" transform="translate({x:.2f} {yy:.2f}) rotate({angle})"><path d="M0 0v20" stroke="#45543b" stroke-width="3" stroke-linecap="round"/><rect x="-10" y="17" width="20" height="16" rx="2" fill="#67705c"/><path d="M-8 22H8m-16 5H8" stroke="#aab08b" stroke-width="1.4"/><path class="glass" d="M-10 33C-31 52-24 84 0 108C24 84 31 52 10 33Z" fill="url(#{["red","gold","sage"][i%3]})"/><path d="M-6 45q-9 17-3 28" fill="none" stroke="#fff5dd" stroke-width="4" stroke-linecap="round" opacity=".75"/><path d="M-3 36l-3 18l6 5l6-5l-3-18" stroke="#a5885b" stroke-width="1" fill="none" opacity=".55"/></g>')
for x in [215,575,950]:
 yy=y(x)
 svg.append(f'<g transform="translate({x} {yy:.2f})"><path d="M0 0q-36-30-30-6q10 14 30 6q36-30 30-6q-10 14-30 6" fill="none" stroke="#741f2b" stroke-width="5"/><path d="M-2 3q-12 25-15 48M2 3q14 22 13 44" fill="none" stroke="#8f2f37" stroke-width="5"/><circle r="4" fill="#a54b47"/></g>')
for x in [345,715,1040]:
 yy=y(x)
 svg.append(f'<g transform="translate({x} {yy:.2f}) rotate(-16)"><path d="M0 0L3 57" stroke="#6f7053" stroke-width="2"/>')
 for k in range(13):
  z=7+3.5*k;w=12+(k%4)*2
  svg.append(f'<path d="M{z/19:.2f} {z:.2f}l-{w} -10m{w} 10l{w} -12" stroke="#526742" stroke-width="1.7" stroke-linecap="round"/>')
 svg.append('<circle cx="0" cy="4" r="4" fill="#9D3935"/><circle cx="8" cy="10" r="4" fill="#9D3935"/><circle cx="-3" cy="14" r="4" fill="#9D3935"/></g>')
svg.append('</svg>');text=''.join(svg);ET.fromstring(text);(p/'assets/garland.svg').write_text(text)
print('13 complete closed glass shapes; all bulb envelopes inside 1200 × 260 viewBox.')
