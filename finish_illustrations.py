from illustrated_cards import start,painted as P,ell as E,line as L,lights,orange,p
import json
G='#526e51';R='#ae5145';B='#7d9c9c';Y='#ddb776';C='#eee0c3';K='#343d38'
def group(s,x=0,y=0,scale=1,rotate=0):return f'<g transform="translate({x} {y}) rotate({rotate}) scale({scale})">{s}</g>'
def cat(sleep=False,color=K):
 white='#fff9ee'
 s='<g data-character="tuxedo-cat">'+P('M-45 45Q-65 10-42-25L-42-64L-16-44Q5-52 26-42L50-61L45-21Q67 12 45 47Q0 67-45 45Z',color)
 s+=L('M-45 39Q-95 39-75 0',color,14)
 s+='<g data-marking="white-tail-tip">'+L('M-77 11Q-78 5-75 0',white,14)+'</g>'
 s+='<g data-marking="white-belly">'+P('M-11 12Q1 20 14 11L19 23Q22 35 8 41Q-8 39-14 28Z',white)+'</g>'
 s+='<g data-marking="white-mittens">'+P('M-30 39Q-24 35-17 39L-16 49Q-24 55-32 49ZM17 40Q24 36 30 40L33 49Q24 56 16 50Z',white)+'</g>'
 if sleep:s+=L('M-25-19q9-8 17 0m25 0q9-8 17 0','#c5bd9a',2.5)
 else:s+=E(-19,-21,7,9,'#b9b77a')+E(24,-21,7,9,'#b9b77a')+E(-18,-20,2.5,6,K)+E(23,-20,2.5,6,K)
 s+='<g data-marking="white-nose-blaze">'+P('M1-17Q-4-9-2-4L7-3Q7-10 1-17Z',white)+'</g>'
 s+='<g data-marking="white-chin">'+P('M-12 1Q2 9 16 1Q17 12 2 14Q-10 13-12 1Z',white)+'</g>'
 s+=P('M-2-4l8 0l-4 5Z','#b89077')+L('M-20 17l-3 22m43-20l3 21','#828b7b',2)+L('M-17-2l-23-3m24 8l-23 3m58-8l23-4m-24 10l24 2','#c8cbbd',1.1)
 s+=L('M-27 46v4m5-5v5m43-4v5m5-6v5','#adb2a0',1)
 return s+'</g>'
def cup():return P('M-25-20h50v35q-25 26-50 0Z',R)+L('M26-13q30-5 16 22l-17 2',R,4)+L('M-10-32q-10-12 0-25m22 25q-10-12 0-25','#9da68c',2)
def tree():
 s=P('M0-110L-32-65h12l-38 48h18L-72 35H72L40-17h18L20-65h12Z',G)+P('M-5 35h10v20H-5Z','#7b6346')
 for x,y in [(-12,-63),(13,-40),(-29,-15),(28,10),(-27,21),(0,14)]:s+=E(x,y,5,5,[Y,R,'#b2a2bc'][int(x)%3])
 return s+L('M0-130v18m-8-9h16',Y,2)
def window(night=True):
 s=P('M-75-85H75V85H-75Z', '#597b80' if night else '#b8ceca')
 for x,y,r in [(-44,-55,2),(46,-36,2),(-12,15,1),(30,45,2)]:s+=E(x,y,r,r,'#f5e7d2')
 if night:s+=E(34,-53,17,17,Y)
 return s+L('M-75-85H75V85H-75ZM0-85V85M-75 0H75','#627052',7)
def gift():return P('M-40-25h80v65h-80Z',R)+P('M-45-37h90v17h-90Z','#d0ad78')+L('M0-37v77',C,6)+L('M0-37q-55-40-34-5q6 7 34 5q55-40 34-5q-6 7-34 5',R,3)
def house():return P('M-58-12L0-65L58-12V65H-58Z',R)+P('M-70-11L0-78L70-11L64-2L0-61L-64-2Z',C)+P('M-34 11h24v29h-24Zm44 0h24v29H10Z',Y)+L('M-22 12v27m44-27v27','#8e674b',2)
def book():return P('M-48-35L0-25L48-35V30L0 40L-48 30Z',C)+L('M0-25v65m-36-58l25 5m-25 5l25 5m24-10l22-5m-22 15l22-5','#a58c6b',2)
def star(x,y):return group(P('M0-12L3-3L12 0L3 3L0 12L-3 3L-12 0L-3-3Z',Y),x,y)
def paper():return P('M-42-64L42-58L39 63L-39 57Z',C)+L('M-24-30l48 4m-48 18l45 3m-45 18l36 2m-36 17l42 3','#9a9f82',2)
def phone():return P('M-22-43h44v86h-44Z',G)+P('M-16-32h32v57h-32Z',C)+L('M-5 34H5','#d2bd95',2)
def ground():return P('M18 305Q189 287 383 310L375 330Q190 340 23 327Z','#dfcdb3')
def base(warm=True):return start()+lights()+ground()
scenes={}
# Chocolate surprise: adult cat pulling a tiny toy from a cracked egg.
scenes[3]=base()+group(cat(),112,240,1.05)+P('M217 211q4-75 49-107q47 33 55 107l-20-8l-18 15l-16-17l-20 14Z','#e9c49a')+P('M215 231l20-14l21 14l19-15l18 15l23-13q8 82-49 83q-56 0-52-70Z',R)+group(gift(),268,191,.35)+star(190,137)
# World taking care of itself while the cat is reading.
scenes[4]=base()+E(290,163,66,66,B)+P('M258 104l9 35l-20 19l33 12l-3 49l29-18l-7-31l28-25l-27-31Z',G)+group(cat(True),118,253,1.1)+group(book(),126,283,.8)+star(207,125)
# Cafe date, occupied seat, coffee and a pastry.
scenes[5]=base()+group(window(False),285,148,.8)+P('M43 215h105v72H43Z',R)+group(cat(),104,224,.8)+L('M190 229h148m-74 0v79m-36 2h71',G,7)+group(cup(),238,214,.75)+E(306,224,20,6,C)+P('M290 216q16-27 34 0l-7 5l-11-7l-11 7Z','#ce935a')
# Film night.
scenes[6]=base()+P('M184 98h184v142H184Z',G)+P('M194 108h164v122H194Z','#b9c8b1')+group(house(),279,171,.52)+P('M42 238h131v54H42Z',R)+group(cat(),111,225,.8)+P('M63 246h95v40H63Z',B)+P('M181 252h40l-5 45h-30Z',C)+E(190,253,8,8,Y)+E(208,251,8,8,Y)
# One crossed-out errand, little dog stealing the pencil.
scenes[7]=base()+group(paper(),254,177,1.25)+L('M219 177l71-7',R,4)+group(cat(),105,250,.95)+L('M148 259l93-26','#c29357',9)+L('M240 233l13-4',K,3)+star(159,142)
# Quiet home and fairy lights.
scenes[8]=base()+group(window(),258,161,1.05)+P('M41 220h143v77H41Z',R)+group(cat(True),118,248,.85)+P('M98 241l69 8l-4 46l-84-5Z',B)+group(cup(),228,291,.5)
# Delivery box inspected by a cat.
scenes[9]=base()+group(cat(),119,227,1.05)+P('M188 230l80-33l84 33v72H188Z','#bc9465')+P('M188 230l80 15l84-15l-25-31l-59-2l-57 5Z','#e0be8f')+L('M268 245v56m-54-37h29m50 0h30','#8c6f50',2)+P('M218 218q45-38 98 0Z','#d99a54')+E(259,212,4,4,R)+E(285,212,4,4,R)
# Protecting quiet: headphones and a sleeping cat at a snowy window.
scenes[10]=base()+group(window(),274,163,.95)+group(cat(True),119,245,1.1)+L('M60 230q-11-97 64-97q65 0 64 84',B,9)+P('M55 205h16v37H55Zm123-6h16v37h-16Z',B)+group(cup(),283,292,.55)
# Patterned socks and a cat investigating them.
scenes[11]=base()+P('M215 119h39v111l-34 44q-32 16-42-9q-5-11 10-25l27-24Z',R)+P('M288 132h39v111l-34 44q-32 16-42-9q-5-11 10-25l27-24Z',G)+L('M215 141h39m34 13h39m-108 35l14 12l14-12m45 8l14 12l14-12',C,4)+group(cat(),102,252,.8)
# Resilience: footsteps lead to a warm house, little dog in scarf.
scenes[12]=base()+P('M18 286Q191 226 381 282L382 327H19Z','#e9e3d0')+group(house(),275,190,1)+group(tree(),76,213,.6)+group(cat(),139,277,.55)+P('M115 264l47 3v10l-47-2Z',R)+L('M191 319q21-36 54-60','#b6beb0',3)+star(199,111)
# Tea by the window.
scenes[13]=base()+group(window(),251,151,1.1)+P('M38 271h333v17H38Z','#a38d6e')+group(cup(),267,258,.85)+group(cat(True),107,253,.82)+group(book(),225,303,.55)
# Early bedtime, cat in a quilt.
scenes[14]=base()+group(window(),302,130,.62)+P('M40 210h304v84H40Z',G)+P('M49 195h285v73H49Z',C)+group(cat(True),111,215,.6)+P('M151 192L335 200V271H146Z',B)+L('M171 197v70m31-67v67m32-65v65m32-63v63m32-61v61m-145-46h175m-175 24h175','#c1c9af',2)+L('M50 294v17m281-17v17',G,6)
# Demands to Santa, a cat acting as a stern secretary.
scenes[15]=base()+group(cat(),113,226,1)+P('M179 236l88-90l91 72l-87 87Z','#dbc19a')+group(paper(),259,174,.93,-12)+L('M180 259l76-53',R,7)+P('M319 114l26-34l19 14l-26 34Z',R)+E(346,82,10,10,C)
# Letting go: an open window, a floating leaf, warm interior.
scenes[16]=base()+group(window(),258,163,1)+L('M183 78l-37 23v159l37-12',G,5)+group(cat(True),98,259,.9)+P('M273 128q-13-44 31-48q28 35-31 48Z','#bba066')+L('M271 134l30-51m-27 51q-29 44 8 61','#afac8b',1.7)+group(cup(),233,288,.5)
# Phone on silent; the reader has better plans.
scenes[17]=base()+group(cat(True),118,243,1)+group(book(),125,281,.9)+group(phone(),285,240,1.05,12)+L('M263 216l35 33',R,3)+group(cup(),271,146,.7)+star(213,153)
# More good days: peaceful night landscape.
scenes[18]=base()+P('M22 292Q182 207 379 278L379 325H22Z',B)+P('M32 286Q184 255 366 289L369 323H30Z','#dce0cd')+group(house(),253,216,.9)+group(tree(),87,242,.65)+E(149,126,24,24,Y)+star(207,104)+star(328,119)+group(cat(True),148,292,.45)
# Candles, a cat enjoying the occasion.
scenes[19]=base()+group(cat(True),112,246,1)+P('M231 203h29v91h-29Zm59-29h34v120h-34Z',R)+P('M243 191q-22-23 1-46q22 25-1 46Zm64-28q-23-26 1-50q23 29-1 50Z',Y)+L('M221 298h48m11 0h55','#8f825f',3)+group(tree(),350,230,.45)
# Reclining proudly; a proper crown is optional.
scenes[20]=base()+P('M42 220h307v72H42Z',R)+group(cat(True),117,222,1.2,75)+P('M179 216Q245 200 323 228L319 264L177 257Z',B)+L('M197 223l-5 31m25-29l-5 32m25-29l-5 32',C,2)+P('M79 186l-10-21l17 7l8-20l9 20l20-5l-10 24Z',Y)+group(cup(),303,301,.55)
# Knitting left unfinished; no tragedy.
scenes[21]=base()+group(cat(True),106,247,.9)+E(278,247,43,39,R)+L('M246 225q49-13 65 32m-65-5q29-29 63-5m-45-37q-3 41 32 68','#dda18a',2)+L('M239 267l103-104m-45 127l-65-121','#8a7959',4)+P('M194 290h72v21h-72Z',B)+L('M195 296h70m-70 8h70',C,2)+L('M246 278q-66-20-81 7q-11 15-34 13',R,2)
# Current version: cat in a mirror, perfectly adequate.
scenes[22]=base()+P('M223 109q66-47 115 8v132q-48 51-115 0Z','#b39669')+P('M231 120q52-43 99 3v119q-48 41-99 0Z','#a7b8ad')+group(cat(),279,214,.58)+L('M279 276v29m-36 2h75','#8e7656',5)+group(cat(),111,247,1.1)+star(183,125)
# The gift is for you.
scenes[23]=base()+group(tree(),286,205,1.1)+group(gift(),229,285,.75)+group(gift(),319,296,.65)+group(cat(),109,248,.95)+L('M150 250l46 21',K,12)+L('M186 266l10 5','#fff9ee',12)+P('M154 178l-30-47l54 20Z',R)+E(127,132,7,7,C)
# Rest is not a prize.
scenes[24]=base()+P('M47 238h301v61H47Z',R)+group(cat(True),163,247,1.25,77)+P('M200 232l123 6v52H190Z',B)+L('M220 240v43m20-41v43m20-41v43',C,2)+group(window(),301,142,.6)+group(cup(),82,303,.5)
# A tiny warm memory, photograph and winter scene.
scenes[25]=base()+P('M164 105l172 14l-17 180l-172-14Z',C)+P('M177 120l144 13l-12 124l-142-12Z',B)+group(house(),244,202,.6)+E(283,156,13,13,Y)+group(cat(True),92,269,.72)+star(113,146)
# January can handle this parcel of errands.
scenes[26]=base()+group(cat(),105,246,.9)+P('M186 123h151v173H186Z',C)+P('M186 123h151v35H186Z',R)+L('M213 112v23m96-23v23',G,5)+L('M225 188h30v61m-43 0h59',G,5)+group(paper(),304,279,.55,14)+L('M174 257q-21-32 5-60',B,3)
# Year in photos, not an appearance review.
scenes[27]=base()+group(cat(),99,246,.9)+P('M186 141l88-21l26 121l-88 21Z',C)+P('M238 178l100 6l-7 122l-100-6Z',C)+P('M245 188l85 5l-5 77l-85-5Z',B)+group(tree(),280,244,.35)+P('M197 150l68-16l17 78l-67 16Z','#bdc7b0')+group(house(),239,190,.3)+star(326,134)
# No year-end accounting: book closed, tea open.
scenes[28]=base()+group(cat(True),103,253,.9)+P('M180 257l118-20l22 51l-118 22Z',R)+P('M185 258l113-15l17 38l-113 22Z',C)+L('M202 302l113-20',R,5)+group(cup(),280,189,.9)+star(187,134)
# The NOT-do list, stamped by a cat paw.
scenes[29]=base()+group(paper(),278,197,1.4,5)+L('M245 174l67-4m-67 27l63-4m-61 27l52-3',R,3)+group(cat(),112,249,1)+L('M153 260l66-33',K,16)+E(215,229,12,10,'#fff9ee')+E(215,229,5,4,'#ad8274')+star(205,112)
# Thank yourself, night window and quiet company.
scenes[30]=base()+group(window(),265,155,1.1)+P('M30 254h174v47H30Z',R)+group(cat(True),117,253,.95)+P('M132 253l59 4v35h-72Z',B)+group(cup(),290,293,.55)+star(66,151)
# New Year with your familiar self: party cat, gifts, tree.
scenes[31]=base()+group(tree(),294,207,1.08)+group(cat(),115,252,1.05)+P('M82 184l35-63l29 65Z',R)+E(118,122,6,6,Y)+group(gift(),239,298,.62)+group(gift(),321,303,.52)+star(181,152)+star(338,102)+L('M184 232q15-15 29 0',Y,2)
alts={3:'Кот открывает шоколадное яйцо с маленьким сюрпризом',4:'Кот читает, пока земной шар справляется самостоятельно',5:'Кот на свидании с кофе и круассаном',6:'Кот смотрит зимний фильм с попкорном',7:'Кот вычёркивает дело из ежедневника',8:'Кот отдыхает дома у заснеженного окна',9:'Кот проверяет коробку с доставкой пиццы',10:'Кот в наушниках бережёт тишину у окна',11:'Кот рассматривает красивые узорчатые носки',12:'Тропинка ведёт к тёплому зимнему дому',13:'Кот и горячий чай у окна',14:'Кот спит под клетчатым одеялом',15:'Кот составляет письмо Деду Морозу',16:'Тихий вечер и лист, улетающий из открытого окна',17:'Кот читает рядом с телефоном в беззвучном режиме',18:'Заснеженный домик под звёздами',19:'Кот отдыхает при свете свечей',20:'Кот в короне лежит на диване',21:'Кот спит рядом с незавершённым вязанием',22:'Кот смотрит на себя в зеркало',23:'Кот и подарки под нарядной ёлкой',24:'Спящий кот под пледом',25:'Кот и фотография тёплого зимнего воспоминания',26:'Кот переносит дела к январскому календарю',27:'Кот рассматривает фотографии года',28:'Закрытая книга дел и чашка горячего чая',29:'Кот вычёркивает пункты из списка',30:'Спящий кот у светящегося ночного окна',31:'Кот в праздничном колпаке у ёлки'}
for day,s in scenes.items():(p/f'assets/illustrations/{day:02}.svg').write_text(s+'</svg>')
f=p/'data.js';v=json.loads(f.read_text().split('=',1)[1].strip().rstrip(';'))
for day,alt in alts.items():v[day-1]['alt']=alt
f.write_text('export const tasks = '+json.dumps(v,ensure_ascii=False,indent=2)+';\n')
print('Created 29 individual illustrated scenes; approved days 1 and 2 retained.')
