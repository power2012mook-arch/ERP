const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1440,height:900}});
  const errs=[]; p.on('pageerror', e=>errs.push(e.message));
  await p.goto('file://'+process.cwd()+'/admin/project_view.html');
  await p.click('a[data-tab="#v-svc"]'); const t = await p.$eval('#v-svc', e=>getComputedStyle(e).display);
  await p.click('[data-pop="#pop-send"]'); const pop = await p.$eval('#pop-send', e=>getComputedStyle(e).display);
  await p.keyboard.press('Escape'); const pop2 = await p.$eval('#pop-send', e=>getComputedStyle(e).display);
  await p.click('[data-panel-toggle="rpanel"]'); const rp = await p.$eval('#rpanel', e=>getComputedStyle(e).display);
  await p.click('[data-dropdown]'); const dd = await p.$eval('#header .util li.open .dropdown', e=>getComputedStyle(e).display);
  await p.click('[data-panel-toggle="rpanel"]'); await p.fill('#memo-input','테스트 메모'); await p.keyboard.press('Enter'); const memo = await p.$eval('#memo-list', e=>e.textContent.includes('테스트 메모'));
  await p.goto('file://'+process.cwd()+'/admin/index.html'); const rp2 = await p.$eval('#rpanel', e=>getComputedStyle(e).display);
  console.log({tab:t, pop, pop2, rpanel_after_toggle:rp, dropdown:dd, memo, rpanel_persist:rp2, errs});
  await b.close();
})();
