import sharp from 'sharp';
import fs from 'node:fs';
import path from 'node:path';

const root = process.cwd();
const items = path.join(root, 'public/assets/items');
const out = path.join(root, 'public/icons');
fs.mkdirSync(out, { recursive: true });

const background = Buffer.from(`
<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#36aefb"/>
      <stop offset="0.62" stop-color="#8adcff"/>
      <stop offset="1" stop-color="#d7f5ff"/>
    </linearGradient>
    <radialGradient id="sunHalo" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#fff29b" stop-opacity="0.95"/>
      <stop offset="1" stop-color="#fff29b" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="wood" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#efc386"/>
      <stop offset="1" stop-color="#c9874a"/>
    </linearGradient>
    <linearGradient id="plate" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#ffffff"/>
      <stop offset="0.6" stop-color="#fff6e4"/>
      <stop offset="1" stop-color="#e4c9a0"/>
    </linearGradient>
    <radialGradient id="gooseHalo" cx="0.48" cy="0.44" r="0.5">
      <stop offset="0" stop-color="#fffbd7"/>
      <stop offset="0.55" stop-color="#ffe36f"/>
      <stop offset="1" stop-color="#ffb22c"/>
    </radialGradient>
    <pattern id="gingham" width="40" height="40" patternUnits="userSpaceOnUse">
      <rect width="40" height="40" fill="#fff4dd"/>
      <rect width="20" height="40" fill="#e84a3c" opacity="0.72"/>
      <rect width="40" height="20" fill="#e84a3c" opacity="0.72"/>
    </pattern>
    <filter id="shadow" x="-30%" y="-30%" width="160%" height="180%">
      <feDropShadow dx="0" dy="10" stdDeviation="10" flood-color="#6b3510" flood-opacity="0.28"/>
    </filter>
  </defs>
  <rect width="512" height="512" fill="url(#sky)"/>
  <circle cx="405" cy="103" r="112" fill="url(#sunHalo)"/>
  <circle cx="405" cy="103" r="54" fill="#ffe05d"/>
  <circle cx="389" cy="87" r="34" fill="#fff199" opacity="0.7"/>
  <g fill="#ffffff" opacity="0.9">
    <ellipse cx="112" cy="104" rx="64" ry="24"/>
    <ellipse cx="86" cy="88" rx="34" ry="23"/>
    <ellipse cx="138" cy="82" rx="39" ry="29"/>
    <ellipse cx="332" cy="180" rx="52" ry="17" opacity="0.72"/>
    <ellipse cx="354" cy="169" rx="30" ry="20" opacity="0.78"/>
  </g>
  <path d="M0 340C84 286 170 292 242 324C318 278 422 280 512 326V512H0Z" fill="#8fd36c"/>
  <path d="M0 374C92 330 176 342 252 366C342 326 432 336 512 368V512H0Z" fill="#b2e57a"/>
  <rect x="0" y="366" width="512" height="34" fill="url(#gingham)"/>
  <rect x="0" y="392" width="512" height="120" fill="url(#wood)"/>
  <path d="M0 412H512M0 458H512M0 500H512" stroke="#9d5a2b" stroke-opacity="0.2" stroke-width="4"/>
  <ellipse cx="256" cy="385" rx="204" ry="146" fill="url(#plate)" stroke="#ffffff" stroke-width="8" filter="url(#shadow)"/>
  <ellipse cx="256" cy="385" rx="180" ry="124" fill="none" stroke="#e9d4b4" stroke-width="4" opacity="0.65"/>
  <circle cx="264" cy="276" r="128" fill="url(#gooseHalo)" stroke="#fff7cf" stroke-width="8" filter="url(#shadow)"/>
</svg>`);

const crown = Buffer.from(`
<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#fff59a"/>
      <stop offset="0.55" stop-color="#ffc52d"/>
      <stop offset="1" stop-color="#ee8c12"/>
    </linearGradient>
  </defs>
  <g transform="translate(206 56) rotate(-10 62 42)">
    <path d="M8 58L2 10L28 28L46 2L64 28L92 10L86 58Z" fill="url(#g)" stroke="#9e5d0d" stroke-width="6" stroke-linejoin="round"/>
    <path d="M10 56C28 50 68 50 86 57L85 70C68 64 29 64 12 70Z" fill="#ffe57f" stroke="#9e5d0d" stroke-width="5" stroke-linejoin="round"/>
    <circle cx="2" cy="11" r="6" fill="#fff2a0" stroke="#9e5d0d" stroke-width="4"/>
    <circle cx="46" cy="3" r="7" fill="#fff2a0" stroke="#9e5d0d" stroke-width="4"/>
    <circle cx="92" cy="11" r="6" fill="#fff2a0" stroke="#9e5d0d" stroke-width="4"/>
    <circle cx="48" cy="54" r="5" fill="#ff5c57" stroke="#9e5d0d" stroke-width="3"/>
  </g>
</svg>`);

async function layered(file, width) {
  return sharp(file).resize(width, width, { fit: 'contain', background: { r: 0, g: 0, b: 0, alpha: 0 } }).png().toBuffer();
}

const composites = [
  { input: background, top: 0, left: 0 },
  { input: await layered(path.join(items, 'leafy_green.png'), 118), left: 8, top: 330 },
  { input: await layered(path.join(items, 'banana.png'), 118), left: 38, top: 246 },
  { input: await layered(path.join(items, 'grapes.png'), 104), left: 31, top: 384 },
  { input: await layered(path.join(items, 'strawberry.png'), 102), left: 96, top: 392 },
  { input: await layered(path.join(items, 'red_apple.png'), 112), left: 168, top: 391 },
  { input: await layered(path.join(items, 'tangerine.png'), 102), left: 260, top: 402 },
  { input: await layered(path.join(items, 'peach.png'), 108), left: 342, top: 388 },
  { input: await layered(path.join(items, 'watermelon.png'), 106), left: 295, top: 305 },
  { input: await layered(path.join(root, 'public/assets/geese/snow.png'), 304), left: 104, top: 140 },
  { input: crown, top: 0, left: 0 },
];

const icon512 = await sharp({
  create: { width: 512, height: 512, channels: 4, background: '#42b8f5' },
})
  .composite(composites)
  .png()
  .toBuffer();

await sharp(icon512).png().toFile(path.join(out, 'icon-512.png'));
await sharp(icon512).resize(192, 192).png().toFile(path.join(out, 'icon-192.png'));
await sharp(icon512).resize(180, 180).png().toFile(path.join(out, 'apple-touch-icon.png'));
await sharp(icon512).resize(64, 64).png().toFile(path.join(out, 'favicon-64.png'));

// Maskable variant: fill the safe zone with more sky by shrinking the whole
// composition slightly on a matching blue backdrop.
const small = await sharp(icon512).resize(422, 422).png().toBuffer();
await sharp({ create: { width: 512, height: 512, channels: 4, background: '#49baf8' } })
  .composite([{ input: small, left: 45, top: 45 }])
  .png()
  .toFile(path.join(out, 'icon-maskable-512.png'));

// Small vector favicon wrapper around the raster illustration.
const b64 = (await sharp(icon512).resize(128, 128).png().toBuffer()).toString('base64');
fs.writeFileSync(
  path.join(out, 'icon.svg'),
  `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><image href="data:image/png;base64,${b64}" width="512" height="512"/></svg>`,
);
console.log('icons written');
