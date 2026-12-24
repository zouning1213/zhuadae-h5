/**
 * Build the H5 and publish the static output to the repository's `gh-pages` branch.
 * Requirements: pnpm, git and an authenticated GitHub CLI (`gh auth login`).
 * The Pages source must be configured to "gh-pages / (root)".
 */
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const isWindows = process.platform === 'win32';

function run(command, args, options = {}) {
  console.log(`$ ${command} ${args.join(' ')}`);
  return execFileSync(command, args, {
    cwd: options.cwd ?? root,
    stdio: options.capture ? ['ignore', 'pipe', 'inherit'] : 'inherit',
    encoding: 'utf8',
    shell: options.shell ?? false,
  });
}

let remoteUrl;
try {
  remoteUrl = run('git', ['remote', 'get-url', 'origin'], { capture: true }).trim();
} catch {
  console.error('No git remote "origin" found. Create a GitHub repository and add it as origin first.');
  process.exit(1);
}

// Build production output (type-checking, Vite build and SW precache injection).
run(isWindows ? 'pnpm.cmd' : 'pnpm', ['build'], { shell: isWindows });

const dist = path.join(root, 'dist');
if (!fs.existsSync(path.join(dist, 'index.html'))) throw new Error('dist/index.html was not produced');

const publishDir = path.join(root, '.tools', 'gh-pages-publish');
fs.rmSync(publishDir, { recursive: true, force: true });
fs.mkdirSync(publishDir, { recursive: true });
fs.cpSync(dist, publishDir, { recursive: true });

run('git', ['init', '-b', 'gh-pages'], { cwd: publishDir });
run('git', ['add', '-A'], { cwd: publishDir });
run('git', ['commit', '-m', 'deploy: publish built H5 to GitHub Pages'], { cwd: publishDir });
run('git', ['remote', 'add', 'origin', remoteUrl], { cwd: publishDir });
run('git', ['push', '--force', 'origin', 'gh-pages'], { cwd: publishDir });
console.log('\nPublished dist/ to the gh-pages branch.');
