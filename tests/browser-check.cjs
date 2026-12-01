const {chromium}=require('/opt/codex/runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const assert=require('node:assert/strict');
(async()=>{
 const b=await chromium.launch({executablePath:'/usr/bin/chromium',headless:true,args:['--no-sandbox']});
 const page=await b.newPage({viewport:{width:390,height:844},acceptDownloads:true});
 await page.clock.install({time:new Date('2026-11-29T12:00:00Z')});
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 const base=process.env.TEST_SITE||'http://localhost:8172/';
 await page.goto(base+'?preview=1');await page.waitForSelector('.door');
 assert.equal(await page.locator('.door').count(),31);
 for(const width of [320,390,768,1440]){await page.setViewportSize({width,height:900});assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),`overflow ${width}`);}
 await page.setViewportSize({width:390,height:844});
 for(const day of [1,8,13,16,31]){
  await page.locator('.door').nth(day-1).click();await page.waitForFunction(()=>document.getElementById('card-art').complete&&document.getElementById('card-art').naturalWidth>0);
  await page.waitForFunction(()=>!document.getElementById('share').disabled);
  assert.ok(await page.locator('#card-text').innerText());
  if(day===1){await page.screenshot({path:'test-output/live-card-mobile.png'}); await page.locator('#share').click();const dl=page.waitForEvent('download');await page.locator('#download-link').click();const download=await dl;assert.equal(download.suggestedFilename(),'december-1.png');await download.saveAs('test-output/browser-saved.png');}
  await page.locator('#card-dialog .close').click();
 }
 await page.reload();assert.ok((await page.evaluate(()=>JSON.parse(localStorage.getItem('new-year-2026-preview')))).includes(31));
 await page.goto(base);await page.locator('.door').first().click();assert.ok(await page.locator('#locked-dialog').isVisible());
 await page.locator('#locked-dialog button').click();
 await page.screenshot({path:'test-output/live-home-mobile.png',fullPage:true});
 assert.deepEqual(errors,[]);console.log('PASS: 31 doors, 320/390/768/1440 layouts, 5 cards and exports, reload persistence, locked dates.');await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
