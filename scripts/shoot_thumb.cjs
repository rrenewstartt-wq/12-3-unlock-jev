// Screenshot thumbnail/thumb.html (a still 3D frame) served from the episode root.
// node scripts/shoot_thumb.cjs <url> <out.png>
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  p.on('console', m => console.log('console:', m.text()));
  await p.goto(process.argv[2]);
  await p.waitForFunction(() => window.__done === true, null, { timeout: 60000 });
  await p.waitForTimeout(500);
  await p.screenshot({ path: process.argv[3] });
  await b.close();
})();
