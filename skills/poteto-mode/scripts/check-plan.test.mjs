import assert from 'node:assert/strict';
import { readFileSync, mkdtempSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { spawnSync } from 'node:child_process';
import { test } from 'node:test';

const template = readFileSync(new URL('../playbooks/multi-phase-plan.md', import.meta.url), 'utf8')
  .split('````markdown\n')[1].split('\n````')[0];
const checker = new URL('./check-plan.mjs', import.meta.url);

function check(plan) {
  const dir = mkdtempSync(join(tmpdir(), 'pstack-plan-'));
  try {
    const path = join(dir, 'plan.md');
    writeFileSync(path, plan);
    const result = spawnSync(process.execPath, [checker.pathname, path], { encoding: 'utf8' });
    return { code: result.status, output: result.stdout + result.stderr };
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
}

test('the shipped plan skeleton satisfies its checker', () => {
  const result = check(template);
  assert.equal(result.code, 0, result.output);
});

test('missing live coverage is rejected', () => {
  const result = check(template.replace(/^- \[ \] Lane 10\..*\n/m, ''));
  assert.equal(result.code, 1);
  assert.match(result.output, /expected 1 to 10/);
});

test('a live scenario must name a pass condition', () => {
  const result = check(template.replace('Pass when <predicate>.', 'Inspect the result.'));
  assert.equal(result.code, 1);
  assert.match(result.output, /has no pass predicate/);
});

test('a plan must retain the execution protocol', () => {
  const result = check(template.replace('### Spawn owners', '### Start work'));
  assert.equal(result.code, 1);
  assert.match(result.output, /Spawn owners/);
});
