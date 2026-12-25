import sharp from 'sharp';
import fs from 'node:fs';
import path from 'node:path';

const root = process.cwd();
const out = path.join(root, 'public/icons');
fs.mkdirSync(out, { recursive: true });

const portraitSrc = path.join(root, 'public/assets/panpan/snow.webp');
if (!fs.existsSync(portraitSrc)) {
  throw new Error('Run python scripts/make_panpan.py first to create the Panpan portrait assets.');
}

// 1. Portrait circle with transparent corners (300 × 300 in a 512 canvas).
const portrait = await sharp(portraitSrc)
  .resize(300, 300, { fit: 'cover' })
  .composite([
    {
      input: Buffer.from(
        '<svg xmlns="http://www.w3.org/2000/svg" width="300" height="300"><circle cx="150" cy="150" r="150" fill="#fff"/></svg>',
      ),
      blend: 'dest-in',
    },
  ])
  .png()
  .toBuffer();

// 2. Branded sky / gingham / halo background with the circular portrait in the middle.
const background = Buffer.from(`
<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#36aefb"/>
      <stop offset="0.6" stop-color="#8ddcff"/>
      <stop offset="1" stop-color="#ffe9c8"/>
    </linearGradient>
    <linearGradient id="halo" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#ffe77d"/>
      <stop offset="0.45" stop-color="#ffb0d0"/>
      <stop offset="1" stop-color="#9c7bff"/>
    </linearGradient>
    <linearGradient id="crown" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#fff7a8"/>
      <stop offset="0.55" stop-color="#ffc72f"/>
      <stop offset="1" stop-color="#ef8a10"/>
    </linearGradient>
    <linearGradient id="ribbon" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#ff7bad"/>
      <stop offset="1" stop-color="#ff527c"/>
    </linearGradient>
    <radialGradient id="sunGlow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#fff6a8" stop-opacity="0.95"/>
      <stop offset="1" stop-color="#fff6a8" stop-opacity="0"/>
    </radialGradient>
    <pattern id="gingham" width="44" height="44" patternUnits="userSpaceOnUse">
      <rect width="44" height="44" fill="#fff4dd"/>
      <rect width="22" height="44" fill="#e94b3f" opacity="0.68"/>
      <rect width="44" height="22" fill="#e94b3f" opacity="0.68"/>
    </pattern>
    <filter id="shadow" x="-30%" y="-30%" width="160%" height="180%">
      <feDropShadow dx="0" dy="10" stdDeviation="11" flood-color="#5a2c12" flood-opacity="0.32"/>
    </filter>
  </defs>
  <rect width="512" height="512" fill="url(#sky)"/>
  <circle cx="408" cy="102" r="118" fill="url(#sunGlow)"/>
  <circle cx="408" cy="102" r="52" fill="#ffe15d"/>
  <circle cx="393" cy="86" r="32" fill="#fff2a0" opacity="0.72"/>
  <g fill="#ffffff" opacity="0.9">
    <ellipse cx="98" cy="108" rx="64" ry="23"/>
    <ellipse cx="72" cy="92" rx="32" ry="22"/>
    <ellipse cx="124" cy="86" rx="38" ry="28"/>
  </g>
  <path d="M0 388C84 336 170 340 250 370C330 326 430 330 512 374V512H0Z" fill="#8fd36c"/>
  <path d="M0 416C92 374 180 386 256 410C342 372 430 380 512 412V512H0Z" fill="#b5e77c"/>
  <rect x="0" y="392" width="512" height="36" fill="url(#gingham)"/>
  <rect x="0" y="420" width="512" height="92" fill="#d99a60"/>
  <path d="M0 446H512M0 482H512" stroke="#9d5a2b" stroke-opacity="0.2" stroke-width="4"/>
  <circle cx="256" cy="252" r="200" fill="#fff8e8" stroke="#ffffff" stroke-width="9" filter="url(#shadow)"/>
  <circle cx="256" cy="252" r="184" fill="url(#halo)"/>
  <circle cx="256" cy="252" r="164" fill="none" stroke="#ffffff" stroke-opacity="0.7" stroke-width="5" stroke-dasharray="4 14" stroke-linecap="round"/>
  <g fill="#fff7a8" opacity="0.96">
    <path d="M81 170l7 16 17 7-17 7-7 16-7-16-17-7 17-7Z"/>
    <path d="M430 190l5 12 13 5-13 5-5 12-5-12-13-5 13-5Z"/>
    <circle cx="430" cy="322" r="6" fill="#ffdf6d"/>
    <circle cx="84" cy="326" r="5" fill="#ffdf6d"/>
  </g>
  <path d="M48 466C48 440 68 422 92 426C106 406 138 408 148 432C172 430 190 448 188 470Z" fill="#ffdf68" opacity="0.9"/>
  <g transform="translate(154 0)">
    <path d="M20 134L4 66L48 94L88 32L128 94L174 62L156 138Z" fill="#ffe574" stroke="#fff8d2" stroke-width="9" stroke-linejoin="round"/>
    <path d="M26 130C60 118 124 118 154 132L152 156C122 144 60 144 28 157Z" fill="url(#crown)" stroke="#fff8d2" stroke-width="7" stroke-linejoin="round"/>
    <circle cx="4" cy="66" r="10" fill="#fff8c0" stroke="#fff" stroke-width="5"/>
    <circle cx="88" cy="32" r="12" fill="#fff8c0" stroke="#fff" stroke-width="5"/>
    <circle cx="174" cy="64" r="10" fill="#fff8c0" stroke="#fff" stroke-width="5"/>
    <circle cx="90" cy="136" r="10" fill="#ff5c7c" stroke="#fff" stroke-width="5"/>
  </g>
  <g transform="translate(314 54) rotate(14)">
    <path d="M0 18C-22 -10 -50 -4 -46 18C-43 38 -18 34 0 22Z" fill="url(#ribbon)" stroke="#fff" stroke-width="6" stroke-linejoin="round"/>
    <path d="M6 18C28 -10 56 -4 52 18C49 38 24 34 6 22Z" fill="url(#ribbon)" stroke="#fff" stroke-width="6" stroke-linejoin="round"/>
    <rect x="-4" y="9" width="22" height="22" rx="8" fill="#ff5c90" stroke="#fff" stroke-width="5"/>
  </g>
</svg>`);

const frameRing = Buffer.from(`
<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
  <circle cx="256" cy="252" r="154" fill="none" stroke="#fffdf7" stroke-width="13"/>
  <circle cx="256" cy="252" r="160" fill="none" stroke="#ffffff" stroke-opacity="0.42" stroke-width="4"/>
  <path d="M254 86L263 104L283 107L268 121L272 141L254 131L236 141L240 121L225 107L245 104Z" fill="#ffdc4a" stroke="#fffdf2" stroke-width="5" stroke-linejoin="round" transform="translate(-147 63) scale(1.04)"/>
</svg>`);

const icon512 = await sharp(background)
  .composite([
    { input: portrait, left: 114, top: 108 },
    { input: frameRing, top: 0, left: 0 },
  ])
  .png()
  .toBuffer();

await sharp(icon512).png().toFile(path.join(out, 'icon-512.png'));
await sharp(icon512).resize(192, 192).png().toFile(path.join(out, 'icon-192.png'));
await sharp(icon512).resize(180, 180).png().toFile(path.join(out, 'apple-touch-icon.png'));
await sharp(icon512).resize(64, 64).png().toFile(path.join(out, 'favicon-64.png'));

// Maskable variant keeps the whole illustration within the safe zone.
const small = await sharp(icon512).resize(416, 416).png().toBuffer();
const maskableBg = Buffer.from(`
<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512">
  <defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#36aefb"/><stop offset="1" stop-color="#ffe9c8"/></linearGradient></defs>
  <rect width="512" height="512" fill="url(#s)"/>
</svg>`);
await sharp(maskableBg)
  .composite([{ input: small, left: 48, top: 48 }])
  .png()
  .toFile(path.join(out, 'icon-maskable-512.png'));

// Small vector favicon wrapper around the rendered raster illustration.
const b64 = (await sharp(icon512).resize(128, 128).png().toBuffer()).toString('base64');
fs.writeFileSync(
  path.join(out, 'icon.svg'),
  `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><image href="data:image/png;base64,${b64}" width="512" height="512"/></svg>`,
);
console.log('icons written');
