import {mkdirSync,cpSync,rmSync,readFileSync,writeFileSync} from 'node:fs';
const read=f=>readFileSync(f,'utf8');
const uri=f=>`data:${f.endsWith('.svg')?'image/svg+xml':f.endsWith('.ttf')?'font/ttf':'image/png'};base64,${readFileSync(f).toString('base64')}`;
rmSync('dist',{recursive:true,force:true});mkdirSync('dist');
for(const f of ['index.html','style.css','app.js','calendar.js','data.js','export.js','artwork.js','assets'])cpSync(f,`dist/${f}`,{recursive:true});
// Fonts and homepage decorations are embedded; painted artwork loads locally on demand.
let css=read('style.css').replace(/url\('([^']+)'\)/g,(all,path)=>path.startsWith('data:')?all:`url('${uri(path)}')`);
let js=['data.js','calendar.js','artwork.js','export.js','app.js'].map(f=>{
 let s=read(f).replace(/^import .*;\n/gm,'').replace(/export /g,'');
 if(f==='export.js')s=s.replace(/dateLabel/g,'exportDateLabel');
 return s;
}).join('\n');
let html=read('index.source.html').replace('<link rel="stylesheet" href="style.css">',`<style>${css}</style>`).replace(/<link rel="preload"[^>]+>/,'').replace('<script type="module" src="app.js"></script>',`<script type="module">${js}</script>`);
html=html.replace(/(src|href)="(assets\/[^\"]+)"/g,(_,attr,path)=>`${attr}="${path.startsWith('assets/hero-tree.svg')?path:uri(path)}"`);
writeFileSync('dist/index.html',html);writeFileSync('standalone.html',html);
