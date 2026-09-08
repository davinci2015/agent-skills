import assert from 'node:assert/strict';
import { cpSync, existsSync, mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { spawnSync } from 'node:child_process';
import { test } from 'node:test';

const entry = new URL('./watch-pr', import.meta.url).pathname;

function fixture(run) {
  const directory = mkdtempSync(join(tmpdir(), 'pstack-runtime-'));
  try { run(directory); }
  finally { rmSync(directory, { recursive: true, force: true }); }
}

test('the actual watcher entry point runs under Node', () => {
  const result = spawnSync(process.execPath, [entry, '--help'], { encoding: 'utf8' });
  assert.equal(result.status, 0, result.stderr);
  assert.match(result.stdout, /Usage: watch-pr/);
});

test('jj checkout inference fails before invoking git or gh, including from a subdirectory', () => fixture(directory => {
  mkdirSync(join(directory, '.jj'));
  const cwd = join(directory, 'nested');
  mkdirSync(cwd);
  for (const args of [[], ['--pr', '42'], ['--owner', 'owner', '--repo', 'repo']]) {
    const result = spawnSync(process.execPath, [entry, ...args], {
      cwd, encoding: 'utf8', env: { ...process.env, PATH: directory },
    });
    assert.notEqual(result.status, 0);
    assert.equal(result.stderr, '');
    assert.match(result.stdout, /explicit-context-required/);
    assert.match(result.stdout, /--owner/);
  }
}));

test('a copied helper without dependencies gives an npm command without installing anything', () => fixture(directory => {
  mkdirSync(join(directory, 'watch-pr'));
  const copy = join(directory, 'watch-pr', 'watch-pr');
  cpSync(entry, copy);
  cpSync(new URL('../bootstrap.ts', import.meta.url), join(directory, 'bootstrap.ts'));
  writeFileSync(join(directory, 'package.json'), '{"type":"module"}\n');
  const result = spawnSync(process.execPath, [copy, '--help'], {
    encoding: 'utf8', env: { ...process.env, PATH: directory, NODE_PATH: '' },
  });
  assert.equal(result.status, 1);
  assert.match(result.stderr, /npm ci --omit=dev --prefix/);
  assert.equal(existsSync(join(directory, 'node_modules')), false);
}));
