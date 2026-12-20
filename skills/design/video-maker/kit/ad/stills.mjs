import { openBrowser, renderStill, selectComposition } from '@remotion/renderer';
import fs from 'fs';
const [dir, out, scale, ...fr] = process.argv.slice(2); const o = { browserExecutable: '/usr/bin/google-chrome', chromeMode: 'chrome-for-testing' };
fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out);
const q = fr.map(Number);
await Promise.all(Array.from({ length: 5 }, async () => { const b = await openBrowser('chrome', o); const c = await selectComposition({ serveUrl: dir, id: 'Ad', puppeteerInstance: b, ...o });
  while (q.length) { const frame = q.shift(); await renderStill({ serveUrl: dir, composition: c, frame, output: `${out}/${String(frame).padStart(4, '0')}.jpeg`, imageFormat: 'jpeg', scale: Number(scale), puppeteerInstance: b, ...o }); } await b.close({ silent: true }); }));
process.exit(0);
