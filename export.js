import {tasks} from './data.js';
const dateLabel = day => `${day} декабря`;
function imageLoaded(src) { return new Promise((resolve,reject)=>{const img=new Image();img.onload=()=>resolve(img);img.onerror=reject;img.src=src;}); }
export async function createCard(day) {
  await document.fonts.load?.('400 72px Handwriting');
  await document.fonts.ready;
  const art = await imageLoaded(`assets/illustrations/${String(day).padStart(2,'0')}.svg`);
  const c=document.createElement('canvas'); c.width=1080;c.height=1920;const ctx=c.getContext('2d');
  const bg=day%3===0?'#9D3935':day%3===1?'#244638':'#F5E7D2', fg=day%3===2?'#244638':'#F5E7D2';
  ctx.fillStyle=bg;ctx.fillRect(0,0,1080,1920);
  // Deterministic paper flecks, with no remote images or cross-origin canvas.
  let seed=day; for(let n=0;n<12000;n++){seed=(seed*16807)%2147483647;const x=seed%1080;seed=(seed*16807)%2147483647;ctx.fillStyle=n%2?'#ffffff08':'#00000008';ctx.fillRect(x,seed%1920,2,2);}
  ctx.strokeStyle='#D4B477';ctx.lineWidth=2;ctx.strokeRect(55,55,970,1810);ctx.strokeRect(70,70,940,1780);
  ctx.textAlign='center';ctx.fillStyle=fg;ctx.font='25px Body';ctx.fillText('ДОЖИТЬ ДО НОВОГО ГОДА',540,166);
  ctx.font='76px Festive';ctx.fillText(dateLabel(day),540,315);
  ctx.drawImage(art,130,365,820,738);
  const maxWidth=820; let fontSize=76,lines;
  do {ctx.font=`400 ${fontSize}px Handwriting`;lines=[];let line='';for(const word of tasks[day-1].text.split(' ')){const next=line?line+' '+word:word;if(ctx.measureText(next).width>maxWidth&&line){lines.push(line);line=word;}else line=next;}if(line)lines.push(line);if(lines.length*fontSize*1.4<=470)break;fontSize-=2;}while(fontSize>38);
  ctx.fillStyle=fg;const lineHeight=fontSize*1.4,start=1200+(470-lines.length*lineHeight)/2;
  lines.forEach((line,i)=>ctx.fillText(line,540,start+i*lineHeight));
  ctx.fillStyle='#D4B477';ctx.beginPath();ctx.moveTo(540,1658);ctx.quadraticCurveTo(545,1685,566,1690);ctx.quadraticCurveTo(545,1695,540,1722);ctx.quadraticCurveTo(535,1695,514,1690);ctx.quadraticCurveTo(535,1685,540,1658);ctx.fill();ctx.fillStyle=fg;ctx.font='29px Body';ctx.fillText('@evgeniya_luginova',540,1790);
  return new Promise((resolve,reject)=>c.toBlob(b=>b?resolve(b):reject(Error('PNG')),'image/png'));
}
