const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const files = process.argv.slice(2);
  for (const f of files) {
    const [name, w] = f.split(':'); const width = parseInt(w||'1440');
    const p = await b.newPage({ viewport:{width, height:900}, deviceScaleFactor:1 });
    const errs=[]; p.on('pageerror', e=>errs.push(e.message)); p.on('console', m=>{ if(m.type()==='error') errs.push(m.text()); });
    await p.goto('file://'+process.cwd()+'/'+name, {waitUntil:'load'}); await p.waitForTimeout(400);
    const out='_build/shots/'+name.replace(/\//g,'_')+'_'+width+'.png';
    await p.screenshot({path:out, fullPage:false}); console.log(out, errs.length?('ERR: '+errs.join(' | ')):'ok'); await p.close();
  }
  await b.close();
})();
