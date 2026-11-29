import {mkdirSync,cpSync,rmSync} from 'node:fs';
rmSync('dist',{recursive:true,force:true});mkdirSync('dist');
for(const f of ['index.html','style.css','app.js','calendar.js','data.js','export.js','assets'])cpSync(f,`dist/${f}`,{recursive:true});
