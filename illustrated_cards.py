from pathlib import Path
import random,json
p=Path(__file__).parent
random.seed(1226)
# A repeating hand-printed pigment pattern; clipped by each painted silhouette.
dots=''.join(f'<circle cx="{random.random()*60:.2f}" cy="{random.random()*60:.2f}" r="{random.uniform(.13,.55):.2f}" fill="{random.choice(["#fff8e9","#17291d"])}" opacity="{random.uniform(.06,.17):.2f}"/>' for _ in range(330))
def start():return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 360"><defs><pattern id="pigment" width="60" height="60" patternUnits="userSpaceOnUse">{dots}</pattern></defs>'
def painted(path,color):return f'<path d="{path}" fill="{color}"/><path d="{path}" fill="url(#pigment)"/>'
def ell(x,y,rx,ry,c):return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#pigment)"/>'
def line(path,c='#373d34',w=2):return f'<path d="{path}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
def orange(x,y,r):return ell(x,y,r,r*.91,'#df853e')+line(f'M{x-3} {y-r*.88}l4-7','#44634b',2)+painted(f'M{x+1} {y-r*.9}q12-13 23-6q-8 12-23 6','#526c47')+line(f'M{x-r*.6} {y-1}q-2 8 3 12','#f0ac63',1.3)
def lights():
 s=line('M5 30Q100 95 200 37Q295-15 396 35','#3d5243',2.5)
 for i in range(13):
  x=8+i*32;y=32+18*__import__('math').sin(i*.6)
  s+=line(f'M{x} {y}l2 12','#3d5243',1.6)+ell(x+2,y+16,4,6,['#c55c49','#e5b960','#8fa68a','#b5a4b6'][i%4])
 return s
# 1: a serious cat, an utterly unreasonable bowl of mandarins, a festive scarf.
s=start()+lights()
s+=painted('M42 323Q153 300 365 320L375 337Q190 350 31 336Z','#d7c5a9')
s+=painted('M69 304Q19 282 37 235Q42 222 51 226Q61 231 51 244Q41 268 82 273Z','#333b37')
s+=painted('M79 296Q57 261 80 205L95 176L87 122Q86 107 99 117L122 136Q147 124 165 137L191 117Q201 111 198 129L189 174Q212 213 204 258Q201 281 189 301Q139 318 79 296Z','#303a37')
s+='<g data-marking="white-tail-tip">'+painted('M36 239Q40 222 51 226Q61 231 51 244L48 248Z','#fff9ee')+'</g>'
s+='<g data-marking="white-belly">'+painted('M127 215Q143 224 157 214L164 246Q160 277 139 282Q120 271 121 248Z','#fff9ee')+'</g>'
s+='<g data-marking="white-mittens">'+painted('M86 282Q96 278 105 283L109 297Q99 306 86 298ZM142 292Q152 286 163 292L165 302Q153 311 141 304Z','#fff9ee')+'</g>'
s+=painted('M96 191Q143 207 193 181L197 204Q144 224 91 209Z','#a84239')
s+=painted('M164 210L188 209L205 264L185 267Z','#a84239')
s+=line('M170 216l14 2m-9 9l14-1m-9 13l14-1m-10 12l15-1','#e2b783',3)
s+=ell(118,161,9,11,'#b9b77a')+ell(166,159,9,11,'#b9b77a')+ell(120,161,3,7,'#222c28')+ell(164,160,3,7,'#222c28')
s+='<g data-marking="white-nose-blaze">'+painted('M141 163Q134 172 137 179L147 179Q148 172 141 163Z','#fff9ee')+'</g>'
s+='<g data-marking="white-chin">'+painted('M128 185Q143 193 158 183Q158 197 143 198Q130 195 128 185Z','#fff9ee')+'</g>'
s+=painted('M137 178l8 1l-4 6Z','#ba8f7b')+line('M141 185v6m-26-6l-29-3m31 10l-29 3m76-12l31-5m-29 13l28 4','#aeb0a1',1.5)
s+=line('M91 256l6 39m56-48l-3 56m-51-4l12 1m39-1l12-1','#697267',2)
# A pale blue footed fruit bowl behind a little avalanche.
s+=painted('M205 257Q273 246 347 258Q337 300 283 307L283 321L309 327L247 327L269 321L270 308Q219 300 205 257Z','#88a8a0')
for x,y,r in [(231,242,22),(273,233,25),(318,241,24),(252,206,23),(294,202,24),(278,170,22)]:s+=orange(x,y,r)
s+=orange(211,319,18)+orange(345,311,19)
s+=painted('M110 229Q151 213 186 240L199 253Q192 266 182 256L157 247Q128 258 110 249Z','#303a37')
s+=painted('M183 242Q197 247 199 253Q192 266 182 256L177 251Z','#fff9ee')
s+=line('M183 249l5 6m-10-2l5 5','#adb2a0',1.2)
for x,y in [(42,120),(232,103),(352,161)]:s+=line(f'M{x} {y-7}l0 14m-7-7h14','#d7ac5f',1.5)
s+='</svg>';(p/'assets/illustrations/01.svg').write_text(s)
# 2: a long dog exercising its right to rest, wool blanket and a reading lamp.
s=start()+lights()
s+=painted('M28 300Q212 283 377 307L367 330Q197 341 32 325Z','#cfbca7')
s+=painted('M49 215Q32 192 48 186Q64 181 68 211L330 211Q336 182 350 187Q363 193 350 215L347 279L52 279Z','#bd6956')
s+=painted('M50 249Q195 236 348 250L344 278L53 280Z','#a55146')+line('M65 281l-5 26m271-26l8 23','#5b5743',7)
s+=painted('M83 212Q118 187 179 202L258 217L281 181L302 177Q316 178 309 192L296 215Q289 248 254 247L116 243Q80 240 83 212Z','#9b9b68')
s+=painted('M268 208Q265 188 274 173L282 145Q289 134 299 148L306 174L342 186Q350 196 337 203L303 202L288 220Z','#a4a773')
s+=painted('M282 165Q258 181 270 211Q283 218 288 197L295 172Z','#6d7854')
s+=line('M307 183q6-5 11 0','#303a37',2.5)+ell(340,193,5,4,'#303a37')
s+=painted('M105 224L80 252Q62 264 48 254Q39 248 47 245L69 243L82 221Z','#9b9b68')
s+=painted('M205 235L186 274Q183 287 171 284L163 280Q159 273 169 266L179 231Z','#9b9b68')
s+=painted('M114 202Q160 193 207 212L217 248L202 267L94 254Q110 235 114 202Z','#587c7d')
for i in range(7):s+=line(f'M{118+i*13} 207l-9 43','#a7b9a7',2)
for i in range(4):s+=line(f'M111 {214+i*10}l92 12','#a7b9a7',2)
s+=painted('M110 202Q68 185 58 201Q57 208 82 213Z','#e0b58d')
# Floor lamp, book abandoned, cup of tea.
s+=line('M35 123v166m-15 4h34','#5c624b',3)+painted('M14 73L50 73L67 119L0 119Z','#dfbd7b')
s+=painted('M284 293L312 282L343 296L319 314Z','#d4b881')+line('M311 286l7 24m-27-13l17 4','#9c6b4d',1)
s+=painted('M348 264h23v22q-12 10-23 0Z','#e3bc80')+line('M371 268q15-3 7 13l-7 1','#a97a50',2)+line('M356 254q-6-7 0-15','#a9b2a0',1.4)
s+='</svg>';(p/'assets/illustrations/02.svg').write_text(s)
f=p/'data.js';v=json.loads(f.read_text().split('=',1)[1].strip().rstrip(';'));v[0]['alt']='Серьёзный кот в шарфе и огромная ваза мандаринов';v[1]['alt']='Длинная собака отдыхает на диване под клетчатым пледом';f.write_text('export const tasks = '+json.dumps(v,ensure_ascii=False,indent=2)+';\n')
