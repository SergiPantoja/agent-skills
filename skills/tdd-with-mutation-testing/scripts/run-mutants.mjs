#!/usr/bin/env node
// Applies each mutant to a scratch copy of the project, one at a time, and runs the tests.
// Usage: node run-mutants.mjs <config.json> <mutants.json>
// The project itself is only read. Results go to <mutants>.results.json.
import { cpSync, existsSync, mkdtempSync, readFileSync, realpathSync, rmSync, symlinkSync, utimesSync, writeFileSync } from 'node:fs';
import { spawn } from 'node:child_process';
import { tmpdir } from 'node:os';
import { isAbsolute, join, relative, resolve } from 'node:path';

const [configPath, mutantsPath] = process.argv.slice(2);
if (!configPath || !mutantsPath) {
  console.error('usage: node run-mutants.mjs <config.json> <mutants.json>');
  process.exit(2);
}
const config = JSON.parse(readFileSync(configPath, 'utf8'));
const mutants = JSON.parse(readFileSync(mutantsPath, 'utf8'));
const project = resolve(config.project);
// Generous default: a mutant that loops forever must not stall the round.
const timeoutMs = config.timeoutMs ?? 120_000;
const windows = process.platform === 'win32';
// Source timestamps written so far, see writeSource.
let clock = Math.ceil(Date.now() / 1000);

// realpath so the containment check below compares like with like (macOS /var is a symlink).
const scratch = realpathSync(mkdtempSync(join(tmpdir(), 'mutants-')));
const results = [];
try {
  for (const path of config.copy) cpSync(join(project, path), join(scratch, path), { recursive: true });
  // Junctions link directories on Windows without admin rights.
  for (const path of config.link ?? []) symlinkSync(join(project, path), join(scratch, path), windows ? 'junction' : undefined);

  const baseline = await run(config.test);
  if (baseline.status !== 'pass') {
    console.error(`baseline is not green (${baseline.status}), fix the suite before mutating:\n${baseline.tail}`);
    process.exitCode = 1;
  } else {
    for (const mutant of mutants) results.push(await apply(mutant));
  }
} finally {
  rmSync(scratch, { recursive: true, force: true });
}

if (!process.exitCode) {
  const count = (status) => results.filter((r) => r.status === status).length;
  const detected = count('killed') + count('timeout');
  const valid = detected + count('survived');
  for (const r of results) console.log(`${r.status.padEnd(11)} ${String(r.id).padEnd(6)} ${r.file}  ${r.rationale ?? r.detail ?? ''}`);
  console.log(`\n${detected} of ${valid} valid mutants detected (score ${valid ? Math.round((100 * detected) / valid) : 0}%),`
    + ` ${count('survived')} survived, ${count('invalid')} invalid, ${count('not-applied')} not applied`);
  writeFileSync(mutantsPath.replace(/\.json$/, '') + '.results.json', `${JSON.stringify(results, null, 2)}\n`);
}

async function apply(mutant) {
  const skip = (detail) => ({ ...mutant, status: 'not-applied', detail });
  if (typeof mutant.file !== 'string' || typeof mutant.find !== 'string' || typeof mutant.replace !== 'string') {
    return skip('file, find and replace must all be strings');
  }
  const file = join(scratch, mutant.file);
  if (!existsSync(file)) return skip('file is not in the scratch copy, check the path and the copy list');
  // A path through a linked directory, or a copied symlink, would write into the real project.
  const target = relative(scratch, realpathSync(file));
  if (target.startsWith('..') || isAbsolute(target)) {
    return skip('file resolves outside the scratch copy, for example through a linked directory');
  }
  const original = readFileSync(file, 'utf8');
  // Mutants are written with \n. A file with Windows line endings needs \r\n to match.
  const eol = (text) => (original.includes('\r\n') ? text.replace(/\r?\n/g, '\r\n') : text);
  const find = eol(mutant.find);
  const occurrences = original.split(find).length - 1;
  if (occurrences !== 1) return skip(`find text occurs ${occurrences} times, needs exactly 1`);

  writeSource(file, original.replace(find, () => eol(mutant.replace)));
  try {
    if (config.validate) {
      const check = await run(config.validate.replaceAll('{file}', file));
      if (check.status !== 'pass') return { ...mutant, status: 'invalid', detail: check.tail };
    }
    const outcome = await run(config.test);
    const status = { pass: 'survived', fail: 'killed', timeout: 'timeout' }[outcome.status];
    return { ...mutant, status, durationMs: outcome.durationMs, detail: status === 'survived' ? '' : outcome.failures };
  } finally {
    writeSource(file, original);
  }
}

// Python bytecode, make and cargo judge staleness by modification time, often in whole seconds.
// A mutant written in the same second as the previous run, at the same size, would be served
// from the cache and survive falsely. Every write therefore moves the file's time forward.
function writeSource(file, text) {
  writeFileSync(file, text);
  clock += 2;
  utimesSync(file, clock, clock);
}

// Runs a shell command in the scratch copy. A timeout kills the whole process tree, not only
// the shell, so a looping test runner cannot outlive the round.
function run(command) {
  return new Promise((done) => {
    const started = Date.now();
    const child = spawn(command, { cwd: scratch, shell: true, detached: !windows });
    let output = '';
    child.stdout.on('data', (chunk) => { output += chunk; });
    child.stderr.on('data', (chunk) => { output += chunk; });
    let timedOut = false;
    const timer = setTimeout(() => {
      timedOut = true;
      try {
        if (windows) spawn('taskkill', ['/pid', String(child.pid), '/T', '/F']);
        else process.kill(-child.pid, 'SIGKILL');
      } catch {}
    }, timeoutMs);
    child.on('close', (code) => {
      clearTimeout(timer);
      const lines = output.trim().split('\n');
      const tail = lines.slice(-25).join('\n');
      // The lines that name what failed, so triage can check a kill came from an assertion.
      const failures = lines.filter((line) => /not ok|fail|error|assert|expected|✗|✖/i.test(line)).slice(0, 20).join('\n') || tail;
      const status = timedOut ? 'timeout' : code === 0 ? 'pass' : 'fail';
      done({ status, tail, failures, durationMs: Date.now() - started });
    });
  });
}
