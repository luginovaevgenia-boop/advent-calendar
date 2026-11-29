import {createRequire} from 'node:module';
import {readFileSync,writeFileSync} from 'node:fs';
const require=createRequire(import.meta.url);
let canvas;
try{canvas=require('@napi-rs/canvas');}catch{canvas=require('/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/@napi-rs/canvas');}
const {createCanvas,loadImage}=canvas;
const source=readFileSync('assets/tree-bows.svg','utf8');
const inner=source.replace(/^<svg[^>]*>/,'').replace(/<\/svg>\s*$/,'');
// Exactly the homepage illustration on opaque paper; iOS supplies its own corner mask.
const icon=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" fill="#fbf4e7"/><svg x="60" y="20" width="392" height="472" viewBox="40 20 320 385">${inner}</svg></svg>`;
writeFileSync('assets/favicon.svg',icon);
const image=await loadImage(Buffer.from(icon));
for(const size of [180,512]){
 const c=createCanvas(size,size),ctx=c.getContext('2d');ctx.drawImage(image,0,0,size,size);
 writeFileSync(`assets/${size===180?'apple-touch-icon-v3.png':'icon-preview.png'}`,c.toBuffer('image/png'));
 if(size===180)writeFileSync('assets/apple-touch-icon.png',c.toBuffer('image/png'));
}
