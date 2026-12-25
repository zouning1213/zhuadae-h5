import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';

const dist = path.resolve('dist');
const swPath = path.join(dist, 'sw.js');
const ALLOWED = new Set([
  '.html', '.js', '.css', '.png', '.webp', '.svg', '.webmanifest', '.woff', '.woff2', '.txt',
]);

function walk(dir, prefix = '') {
  const result = [];
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const rel = prefix ? `${prefix}/${entry.name}` : entry.name;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) result.push(...walk(full, rel));
    else if (ALLOWED.has(path.extname(entry.name).toLowerCase())) result.push(rel);
  }
  return result;
}

const files = walk(dist)
  // The 256px Fluent PNGs are the licensed source/fallback for the HD WebP set
  // that the app actually loads; don't make installs download both copies.
  .filter((rel) => rel !== 'sw.js' && !/^assets\/items\/[^/]+\.png$/i.test(rel))
  .sort();
const swTemplate = fs.readFileSync(swPath, 'utf8');
const hash = crypto.createHash('sha256');
hash.update(swTemplate);
for (const rel of files) {
  hash.update(rel);
  hash.update(fs.readFileSync(path.join(dist, rel)));
}
const version = hash.digest('hex').slice(0, 10);
let sw = swTemplate;
const payload = JSON.stringify(files);
if (!sw.includes('/*__PRECACHE__*/') || !sw.includes('/*__CACHE_NAME__*/')) {
  throw new Error('sw.js is missing precache placeholders');
}
sw = sw.replace('/*__PRECACHE__*/ []', `/*__PRECACHE__*/ ${payload}`);
sw = sw.replace("/*__CACHE_NAME__*/ 'zhuadae-h5-v1'", `/*__CACHE_NAME__*/ 'zhuadae-h5-${version}'`);
fs.writeFileSync(swPath, sw);
console.log(`Precached ${files.length} files into zhuadae-h5-${version}`);
