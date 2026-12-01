import {artPath} from './artwork.js';
import {tasks} from './data.js';
const dateLabel = day => `${day} декабря`;
function imageLoaded(src) { return new Promise((resolve,reject)=>{const img=new Image();img.onload=()=>resolve(img);img.onerror=reject;img.src=src;}); }
export async function createCard(day) {
  await document.fonts.load?.('400 72px Handwriting');
  await document.fonts.load?.('400 64px Body');
  await document.fonts.ready;
  const art = await imageLoaded(artPath(day));
  const c=document.createElement('canvas'); c.width=1080;c.height=1920;const ctx=c.getContext('2d');
  const bg='#fbf4e7', fg='#244638';
  ctx.fillStyle=bg;ctx.fillRect(0,0,1080,1920);
  ctx.fillStyle=day%2?'#9e4632':'#526742';
  for(let band=0;band<21;band+=2){const left=Math.round(band*1080/21),right=Math.round((band+1)*1080/21);ctx.fillRect(left,0,right-left,1920);}
  ctx.beginPath();ctx.roundRect(60,60,960,1800,64);ctx.fillStyle=bg;ctx.fill();ctx.strokeStyle='#9e4632';ctx.lineWidth=2;ctx.stroke();
  let seed=day;for(let n=0;n<9000;n++){seed=(seed*16807)%2147483647;const x=seed%1080;seed=(seed*16807)%2147483647;ctx.fillStyle=n%2?'#ffffff09':'#00000006';ctx.fillRect(x,seed%1920,2,2);}
  ctx.textAlign='center';ctx.fillStyle=fg;ctx.font='25px Body';ctx.fillText('МАЛЕНЬКИЕ РАДОСТИ ДЕКАБРЯ',540,166);
  ctx.font='64px Body';ctx.fillText(dateLabel(day),540,315);
  const scale=Math.min(820/art.naturalWidth,738/art.naturalHeight);
  const aw=art.naturalWidth*scale,ah=art.naturalHeight*scale;
  ctx.drawImage(art,540-aw/2,365+(738-ah)/2,aw,ah);
  const maxWidth=780; let fontSize=76,lines;
  do {ctx.font=`400 ${fontSize}px Handwriting`;lines=[];let line='';for(const word of tasks[day-1].text.split(' ')){const next=line?line+' '+word:word;if(ctx.measureText(next).width>maxWidth&&line){lines.push(line);line=word;}else line=next;}if(line)lines.push(line);if(lines.length*fontSize*1.4<=470)break;fontSize-=2;}while(fontSize>38);
  ctx.fillStyle=fg;const lineHeight=fontSize*1.4,start=1200+(470-lines.length*lineHeight)/2;
  lines.forEach((line,i)=>ctx.fillText(line,540,start+i*lineHeight));
  ctx.strokeStyle='#741f2b';ctx.lineWidth=7;ctx.beginPath();ctx.moveTo(540,1680);ctx.bezierCurveTo(460,1625,445,1695,540,1680);ctx.bezierCurveTo(620,1625,635,1695,540,1680);ctx.moveTo(537,1683);ctx.quadraticCurveTo(520,1710,516,1730);ctx.moveTo(543,1683);ctx.quadraticCurveTo(560,1710,564,1730);ctx.stroke();ctx.fillStyle=fg;ctx.font='29px Body';ctx.fillText('@evgeniya_luginova',540,1790);
  return new Promise((resolve,reject)=>c.toBlob(b=>b?resolve(b):reject(Error('PNG')),'image/png'));
}
