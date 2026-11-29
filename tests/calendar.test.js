import {test} from 'node:test';
import assert from 'node:assert/strict';
import {availableDay,daysUntilNewYear,readProgress} from '../calendar.js';
import {tasks} from '../data.js';
import {readFileSync,readdirSync} from 'node:fs';
test('local midnight, past and future dates, permanent archive',()=>{
 for(const [d,expected] of [[new Date(2026,10,30,23,59,59),0],[new Date(2026,11,1),1],[new Date(2026,11,15,23,59,59),15],[new Date(2026,11,16),16],[new Date(2026,11,31),31],[new Date(2027,0,1),31],[new Date(2028,5,1),31]]) assert.equal(availableDay(d),expected);
 assert.equal(availableDay(new Date(2026,0,1),true),31);
});
test('countdown uses calendar days',()=>{assert.equal(daysUntilNewYear(new Date(2026,10,28,23,59)),34);assert.equal(daysUntilNewYear(new Date(2026,11,31,23,59)),1);});
test('progress survives roundtrip and malformed storage',()=>{
 const data=new Map();const s={getItem:k=>data.get(k),setItem:(k,v)=>data.set(k,v)};
 s.setItem('a',JSON.stringify([1,7,31]));assert.deepEqual([...readProgress(s,'a')],[1,7,31]);s.setItem('a','broken');assert.equal(readProgress(s,'a').size,0);s.setItem('a','[0,1,32,"2",null]');assert.deepEqual([...readProgress(s,'a')],[1]);assert.equal(readProgress({getItem(){throw Error();}},'a').size,0);
});
test('31 distinct local vector illustrations and exact task coverage',()=>{assert.equal(tasks.length,31);assert.equal(new Set(tasks.map(t=>t.text)).size,31);const files=readdirSync(new URL('../assets/illustrations/',import.meta.url));assert.equal(files.length,31);const svgs=files.map(f=>readFileSync(new URL('../assets/illustrations/'+f,import.meta.url),'utf8'));assert.equal(new Set(svgs).size,31);assert.ok(svgs.every(s=>s.includes('viewBox="0 0 400 360"')));});

test('Yakutsk and Moscow unlock at their own midnight',()=>{
 const previous=process.env.TZ;
 try {
  process.env.TZ='Asia/Yakutsk';
  assert.equal(availableDay(new Date('2026-11-30T15:00:00Z')),1);
  process.env.TZ='Europe/Moscow';
  assert.equal(availableDay(new Date('2026-11-30T15:00:00Z')),0);
  assert.equal(availableDay(new Date('2026-11-30T21:00:00Z')),1);
 } finally { if(previous===undefined) delete process.env.TZ; else process.env.TZ=previous; }
});

test('every date has a full painted illustration and a lightweight thumbnail',async()=>{
 const {artPath}=await import('../artwork.js');
 const hashes=new Set();
 for(let day=1;day<=31;day++){
  for(const thumbnail of [false,true]){
   const bytes=readFileSync(new URL('../'+artPath(day,thumbnail),import.meta.url));
   assert.equal(bytes.subarray(8,12).toString(),'WEBP');
   assert.ok(bytes.length>1000);
   if(thumbnail)assert.ok(bytes.length<50000,'thumbnail must stay lightweight');
   else hashes.add(bytes.toString('base64'));
  }
 }
 assert.equal(hashes.size,31);
});
