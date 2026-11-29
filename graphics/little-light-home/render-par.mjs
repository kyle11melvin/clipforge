// Render one slice of the film's frames (so several browsers can share the work):
//   node render-par.mjs <comp.html> <framesDir> <fps> <firstFrame> <lastFrame+1> [WxH]
import { createRequire } from 'node:module'; import { resolve } from 'node:path';
const require = createRequire(import.meta.url); const { chromium } = require('playwright');
const [comp, dir, fps, a, b, size = '1920x1080'] = process.argv.slice(2); const [width, height] = size.split('x').map(Number);
const browser = await chromium.launch().catch(() => chromium.launch({ executablePath: process.env.CLIPFORGE_CHROMIUM || '/opt/pw-browsers/chromium' })); const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: 1 });
await page.goto('file://' + resolve(comp)); await page.waitForTimeout(500);
for (let f = +a; f < +b; f++) {
  await page.evaluate(t => window.seek(t), f / +fps);
  await page.screenshot({ path: `${dir}/f_${String(f).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 95 });
}
await browser.close(); console.log('done', a, b);
