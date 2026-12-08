// Render a client logo kit (SVG + PNG on colour + transparent PNG) from master SVGs.
//
// Usage: node render_logo_kit.js kit.json OUT_DIR
//
// kit.json:
// {
//   "brand": "Acme",
//   "backgrounds": { "PureWhite": "#F5FAF9", "Primary": "#0E7C7B", "Deep": "#052C2C", "Tint": "#D7EEEC", "Black": "#1C1B17" },
//   "files": [
//     // group: "01-Logo" or "02-Icon"; name: final file stem; svg: full SVG markup (already recoloured)
//     { "group": "01-Logo", "name": "Acme_Logo-H-01_FullColour", "svg": "<svg ...>", "kind": "H" },
//     ...
//   ],
//   "onColour": [
//     // which file to place on which background for the 02-PNG folder
//     { "group": "01-Logo", "file": "Acme_Logo-H-01_FullColour", "bg": "PureWhite", "out": "Acme_Logo-H-01_FullColour-on-PureWhite" },
//     ...
//   ]
// }
//
// Produces OUT_DIR/01-SVG/<group>/*.svg (tight viewBox, no frame, no background),
//          OUT_DIR/03-PNG-Transparent/<group>/*.png (4x, transparent, no frame),
//          OUT_DIR/02-PNG/<group>/*.png (3240px squares on brand colour).
// Uses the pre-installed Playwright Chromium.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const [, , cfgPath, out] = process.argv;
if (!cfgPath || !out) { console.error('usage: node render_logo_kit.js kit.json OUT_DIR'); process.exit(1); }
const K = JSON.parse(fs.readFileSync(cfgPath, 'utf8'));
const mk = p => fs.mkdirSync(p, { recursive: true });

(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage();
  const tight = {};
  for (const f of K.files) {
    for (const d of ['01-SVG', '03-PNG-Transparent']) mk(path.join(out, d, f.group));
    await pg.setContent(`<html><body style="margin:0">${f.svg}</body></html>`);
    // Tighten the viewBox to the artwork so files carry no frame or padding.
    const t = await pg.evaluate(() => {
      const s = document.querySelector('svg'); const bb = s.getBBox();
      const x = Math.floor(bb.x * 100) / 100, y = Math.floor(bb.y * 100) / 100;
      const w = Math.ceil((bb.width + (bb.x - x)) * 100) / 100, h = Math.ceil((bb.height + (bb.y - y)) * 100) / 100;
      s.setAttribute('viewBox', `${x} ${y} ${w} ${h}`); s.setAttribute('width', w); s.setAttribute('height', h);
      return s.outerHTML;
    });
    tight[f.name] = { svg: t, kind: f.kind || 'H' };
    fs.writeFileSync(path.join(out, '01-SVG', f.group, f.name + '.svg'), '<?xml version="1.0" encoding="UTF-8"?>\n' + t.trim() + '\n');
    const [w, h] = await pg.evaluate(() => { const s = document.querySelector('svg'); return [+s.getAttribute('width'), +s.getAttribute('height')]; });
    const p2 = await b.newPage({ deviceScaleFactor: 4, viewport: { width: Math.ceil(w), height: Math.ceil(h) } });
    await p2.setContent(`<html><body style="margin:0;background:transparent">${t}</body></html>`);
    await p2.locator('svg').screenshot({ path: path.join(out, '03-PNG-Transparent', f.group, f.name + '.png'), omitBackground: true });
    await p2.close();
  }
  // On-colour squares: 540 css px at 6x = 3240 px.
  const p3 = await b.newPage({ deviceScaleFactor: 6, viewport: { width: 540, height: 540 } });
  const size = { H: 'width:67%;height:auto', W: 'width:60%;height:auto', V: 'height:44%;width:auto', I: 'height:38%;width:auto' };
  for (const o of K.onColour || []) {
    mk(path.join(out, '02-PNG', o.group));
    const src = tight[o.file]; if (!src) { console.error('missing', o.file); continue; }
    const svg = src.svg.replace(/width="[^"]*" height="[^"]*"/, `style="${size[src.kind] || size.H}"`);
    await p3.setContent(`<html><body style="margin:0"><div style="width:540px;height:540px;background:${K.backgrounds[o.bg]};display:flex;align-items:center;justify-content:center">${svg}</div></body></html>`);
    await p3.locator('div').screenshot({ path: path.join(out, '02-PNG', o.group, o.out + '.png') });
  }
  await b.close();
  console.log('done', Object.keys(tight).length, 'masters,', (K.onColour || []).length, 'on-colour PNGs');
})();
