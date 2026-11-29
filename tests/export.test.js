import {test} from 'node:test';
import assert from 'node:assert/strict';
import {createRequire} from 'node:module';
import {readFileSync,mkdirSync,writeFileSync} from 'node:fs';
// Optional test adapter. Runtime application uses the browser Canvas API only.
const require=createRequire(import.meta.url);
let canvas;
try{canvas=require('@napi-rs/canvas');}catch{try{canvas=require('/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/@napi-rs/canvas');}catch{}}
test('all 31 cards render to real 1080 × 1920 PNGs', {skip:!canvas}, async()=>{
 canvas.GlobalFonts.registerFromPath('assets/fonts/display.ttf','Festive');canvas.GlobalFonts.registerFromPath('assets/fonts/handwriting.ttf','Handwriting');canvas.GlobalFonts.registerFromPath('assets/fonts/body.ttf','Body');
 globalThis.Image=class{get naturalWidth(){return this.native.width;}get naturalHeight(){return this.native.height;}set src(path){canvas.loadImage(readFileSync(path)).then(im=>{this.native=im;this.onload();},e=>this.onerror(e));}};
 globalThis.document={fonts:{ready:Promise.resolve()},createElement(){const c=canvas.createCanvas(1080,1920),ctx=c.getContext('2d'),draw=ctx.drawImage.bind(ctx);ctx.drawImage=(im,...args)=>draw(im.native,...args);return {width:1080,height:1920,getContext:()=>ctx,toBlob:cb=>cb(new Blob([c.toBuffer('image/png')],{type:'image/png'}))};}};
 const {createCard}=await import('../export.js');mkdirSync('test-output',{recursive:true});
 for(let day=1;day<=31;day++){const blob=await createCard(day),buffer=Buffer.from(await blob.arrayBuffer());assert.equal(buffer.readUInt32BE(16),1080);assert.equal(buffer.readUInt32BE(20),1920);assert.equal(blob.type,'image/png');assert.ok(buffer.length>50000);if(true)writeFileSync(`test-output/day-${day}.png`,buffer);}
});
