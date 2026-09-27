---
name: mutation-testing
description: Measures whether a test suite would catch real bugs by applying small deliberate faults (mutants) to a scratch copy of the code, one at a time, and running the tests against each. Sizes the round to the change, runs a test-aware round and, for new or high-stakes logic, a blind round in which a subagent that never sees the tests writes the mutants, triages every survivor as equivalent, cosmetic, unproductive, a gap or undecided, adds tests only for real gaps, and then consolidates the tests it added. Use after implementing or changing code that has tests, when new tests passed on their first run, before declaring tested work done, or when asked whether the tests are good enough.
---

# Mutation testing

A passing suite shows the code satisfies the tests. It does not show the tests would notice the
code being wrong. Mutation testing checks that directly: introduce one small bug, run the
suite, see whether anything fails. A mutant no test notices marks behaviour nobody checks.

## Rules

- Never mutate the working tree. Mutants go into a scratch copy. The real repository is only read.
- One mutant at a time. Two bugs at once can mask each other.
- The suite passes on the unmodified copy first. On a red baseline every mutant looks killed.
- A mutant is killed only when a test fails. An error the mutated code throws inside a test
  counts as a failure. A mutant that stops the code from parsing or
  compiling is invalid and does not count. A mutant that hangs the suite counts as detected
  (timeout), but look at why.
- Mutate code that decides behaviour. Skip arid code: logging, debug output, comments, the
  wording of messages nothing depends on.
- A survivor is information, not a failure. Triage it before writing anything.
- Never weaken, skip or delete an existing test to improve a round.

## Workflow

Copy this checklist into your response and tick it off as you go:

```
Mutation round:
- [ ] 1. Scope: target files, the behaviours they promise, and the size of the round
- [ ] 2. Runner config and a green baseline
- [ ] 3. Test-aware round (you)
- [ ] 4. Blind round (subagent, never sees the tests), if the size calls for one
- [ ] 5. Triage every survivor
- [ ] 6. Close each gap with a test that fails against its mutant
- [ ] 7. Repeat the blind round until no gap survives, within the size's limit
- [ ] 8. Consolidate the tests the rounds added
- [ ] 9. Report
```

### 1. Scope

Mutate the code that changed, plus code whose behaviour the change affects. Leave the rest of
the codebase alone: whole-codebase rounds drown the signal.

Write the promises, one line each: the invariants, edge cases and error paths this code must
honour. Take them from the spec, the issue or the design notes, never from the tests. Both
rounds use this list.

Size the round to the change. A full round costs a subagent and several suite runs per
mutant, which a one-line fix does not repay.

| Size | The change | Rounds |
|---|---|---|
| None | Changes no behaviour: renames, formatting, comments, docs, or a change a type or compile check fully covers | No round. Say so, and why, in the report. |
| Small | A fix or change inside one function or a few lines of logic, off the high-stakes paths below | Test-aware round only, 2 to 8 mutants: one per new or changed test and one per promise |
| Standard | New logic, a new feature, several functions, or any change to parsing, calculations or state transitions | Test-aware round, then one blind round. A second blind round only if the first found a gap. |
| High stakes | Money, permissions or authentication, data loss or migrations, security boundaries, concurrency, or anything hard to undo once shipped | Test-aware round, then blind rounds until one finds no gap, at most three |

Between two sizes, pick the larger. When the user asks for mutation testing by name, use at
least Standard. The user can ask for any other size. Record the size and the reason for it.

Budget 10 to 30 mutants per round for a feature-sized change, at most two per line, spread in
proportion to how much decision-making each file holds, not its line count. The budget is a
ceiling, not a target. A round that must reach a number fills the rest with faults nobody would
write, and each one that survives asks for a test.

### 2. Runner config and baseline

The runner is `scripts/run-mutants.mjs` in this skill's directory (Node 18 or newer, no
dependencies). Run it from there; do not copy it into the project. It works for any project
language, with the caveats in Portability below. Write its config in a scratch directory
outside the repository, and keep the mutants files there too:

```json
{
  "project": "/absolute/path/to/repo",
  "copy": ["src", "test", "package.json"],
  "link": ["node_modules"],
  "test": "npm test",
  "validate": "node --check {file}",
  "timeoutMs": 120000
}
```

- `copy`: everything the tests need. `link`: large directories to symlink instead of copying,
  such as installed dependencies. Symlinked paths are never mutated: the runner skips any
  mutant whose file resolves outside the scratch copy.
- `test`: the command that runs the relevant tests. Exit code 0 means pass. Narrow it to the
  affected tests if the full suite is slow, and use the same command for the baseline.
- `validate`: a check run after each mutation, with `{file}` replaced by the mutated file's
  path where the command needs one. It separates invalid mutants from killed ones. **Required
  for compiled or type-checked languages.** Without it, a mutant that does not compile makes
  the test command fail and is counted as killed. Use the compile or type check, such as
  `cargo check`, `go build ./...`, `npx tsc --noEmit`, `mvn -q compile` or `dotnet build`.
  For interpreted languages it catches syntax errors: `python -m py_compile {file}`,
  `node --check {file}`, `ruby -c {file}`.
- `timeoutMs`: about ten times the baseline duration.

Mutants go in a JSON array:

```json
[
  { "id": "B1", "file": "src/cart.js", "category": "boundary", "consequence": "wrong result",
    "find": "if (quantity > limit)", "replace": "if (quantity >= limit)",
    "rationale": "an order of exactly the limit would be refused" }
]
```

`find` must occur exactly once in the file, so include enough surrounding code to make it
unique. `rationale` names the observable behaviour that changes and for which input. If the
mutant survives, the rationale is the idea for the missing test. `consequence` says what a
user would see if the mutant shipped. The runner ignores it and copies it into the results.

Run `node <skill-dir>/scripts/run-mutants.mjs config.json mutants.json`. It runs the baseline
first and refuses to continue if it is red, then prints one status per mutant and the score,
and writes `mutants.results.json` with the failing lines of each killed mutant.

| Status | Meaning | Counts toward score |
|---|---|---|
| `killed` | a test failed | detected |
| `timeout` | the suite hung | detected |
| `survived` | every test passed | not detected |
| `invalid` | the validate command failed | no |
| `not-applied` | `find` did not occur exactly once, or the file is missing or outside the scratch copy, so fix the mutant | no |

Score = detected / (detected + survived). It describes the round. It is not a target.

### 3. Test-aware round (you)

Goal: show that each test can fail for the reason it exists. For every test written or changed,
write one mutant that should break that test, derived from what the test is for. Add one
mutant per promise from step 1. In the results, check the killing test is the intended one:
the failing lines name it.

A test that no mutant can break, or that only ever fails along with everything else, may be
asserting nothing specific. Look at it.

This round is biased by construction, because the author of the tests picks the mutants. It
shows the tests are sensitive. It cannot show they are complete. Step 4 does that.

### 4. Blind round (subagent, Standard and High stakes)

You cannot find what you forgot to test. A subagent that has never seen the tests can. Build
the blindness into what it is given rather than relying on an instruction:

1. Make a source-only copy in a new scratch directory: the target files, whatever they import,
   and the spec or design notes. Leave out every test file, fixture and test helper. List the
   directory to confirm.
2. Spawn one subagent with the brief below. Do not mention test names, what the tests cover,
   or what you are worried about. That is the bias this round exists to remove.
3. It writes `mutants.json` into the source-only copy and stops. It runs nothing.
4. Run the runner yourself against the real project with that file.

Brief, with the braces filled in:

```
You are writing mutants for a mutation-testing round. A mutant is one small, deliberate bug
that a good test suite should catch. You will not see the tests, on purpose: your job is to
find behaviour they might not check.

Source: {SOURCE_ONLY_DIR} holds the code under test and {SPEC_FILES}. Read only this
directory. Do not look for, open or ask about test files anywhere. Do not run any command
that executes the code. Do not modify any file except the output file.

Target files: {TARGET_FILES}
What this code promises: {ONE_LINE_PER_PROMISE}
Already tried in earlier rounds, do not repeat: {PREVIOUS_MUTANT_SUMMARIES or "none"}

Write up to {N} mutants to {SOURCE_ONLY_DIR}/mutants.json. Write fewer if the code has fewer
decisions worth breaking, and do not pad to reach the number. Use a JSON array of objects with
the keys id, file, category, consequence, find, replace, rationale:
- file is relative to the project root, for example src/cart.js
- consequence is what a user would see if the mutant shipped, one of wrong result, lost or
  duplicated data, crash, wrong or missing error, diagnostic only
- find is an exact substring that occurs exactly once in that file; include surrounding code
  to make it unique
- replace is the mutated text
- rationale is one sentence naming the observable behaviour that changes and an input that
  would show it

Aim for faults a competent engineer could plausibly ship:
- About half from the promises above. For each, ask how the code could break it while still
  looking right.
- The rest wherever the code makes a decision: boundaries (< and <=, off by one), inverted or
  dropped conditions, wrong operator or operand, a constant or unit changed, a default return,
  a deleted guard or side effect, missing-value handling (null read as 0, optional chaining
  removed), wrong key or field, wrong scope (per item instead of global), a swallowed error or
  wrong fallback, two same-typed arguments swapped.
Every mutant must change behaviour for at least one input you can name. Prefer the first four
consequences. Write a diagnostic-only mutant only when a promise names that output. Skip
logging, comments and message wording. At most two mutants per line. Spread them across the
target files in proportion to how much logic each holds.

When done, reply with the file path and a table of id, file, category, consequence and
rationale.
```

### 5. Triage every survivor

| Class | How to recognise it | Action |
|---|---|---|
| Equivalent | No input can tell mutant and original apart, for example `>` versus `>=` where equality cannot occur, or two independent statements reordered | Record it with the reason. No test. |
| Cosmetic | Changes only log text, message wording or speed | Record it. No test, unless the text is a contract, such as CLI output or an API error body. |
| Unproductive | A test could kill it but would not improve the suite. Examples are a test that would pin an arbitrary constant rather than a promise, a test of output that only feeds diagnostics or that every normal run shows, since running the code checks that, and a fault nobody would plausibly write whose only effect is a reported count, not a result | Record it with the reason. No test. Never use this class for a mutant that breaks a promise from step 1. |
| Gap | Changes behaviour for an input the code must handle | Close it in step 6. |
| Undecided | Changes behaviour, but nothing says which version is right | Ask the human or settle it in the spec, then treat it as a gap or equivalent. |

An equivalence claim needs a written reason. If you cannot say why no input distinguishes the
two, treat it as a gap and try to write the test. If the test turns out to be impossible, it
was equivalent after all.

Glance at the kills too. A mutant killed only by one broad end-to-end test means the behaviour
has no focused test. Note it. Add a focused test only if the behaviour is one of the promises.

### 6. Close each gap

1. Look for an existing test of the same behaviour. One more assertion or one more input there
   is better than a new test that repeats its setup.
2. Write or extend a test for the behaviour in the mutant's rationale, through the public
   interface, with an expected value derived independently: by hand, from the spec, or with a
   separate script. Never run the code and paste its output into the assertion.
3. Apply that mutant alone (a one-entry mutants file) and watch the test fail on its
   assertion, or on the error the mutated code throws. A missing import is not a failure.
4. Run the test against the real code and watch it pass.
5. Rerun the round's full mutant list, since the test may kill other survivors too.

The mutant is the red step. A new test that passes against the mutant has not closed the gap.

### 7. Repeat

Spawn a fresh subagent for each blind round and pass it the summaries of every mutant tried so
far. Stop when a round produces no gap, or at the limit for the size from step 1: one extra
blind round for Standard, three blind rounds in total for High stakes. Unproductive survivors do
not count as gaps. The aim is a suite that catches plausible faults, not a perfect score.
Equivalent mutants make 100% unreachable in general, and a reviewer asked to find gaps will
always report some.

### 8. Consolidate

A round closes one gap at a time, so it tends to leave several small tests where one would do.
Before reporting, read the tests the rounds added as a set.

- Merge tests that check one behaviour on the same input into one test. Several assertions are
  fine when they check that one behaviour.
- Turn a near-copy of an existing test into another input of that test.
- For each new test, list the mutants no other test kills. The `detail` of each killed mutant
  in `mutants.results.json` holds the failing lines, which name the tests it broke. A test with
  no unique kill is a candidate to merge or drop.
- Decide each candidate by what it protects, not by the count. A suite cut to the minimum that
  kills every mutant catches fewer real faults as the code changes.
- Rerun the whole mutant list. No gap may reopen.

### 9. Report

```
Mutation testing: <scope>
Size: standard (new discount calculation across two functions)
round        mutants  valid  detected  survived (equivalent / cosmetic / unproductive / gap / undecided)
test-aware        12     12        12         0
blind 1           20     19        16         3 (1 / 0 / 1 / 1 / 0)
blind 2           15     15        15         0
Gaps closed: B1-7 refund of exactly the limit -> "refunds an order at the limit"
Still surviving: B1-3 equivalent, quantity is never negative before this line
Unproductive: B1-5 the cache size, an arbitrary constant no promise names
Invalid: B1-11 (syntax), not counted
Tests added: 3, 2 after consolidation
```

Put the same numbers in the commit message body.

## Portability

The runner needs Node 18 or newer on the machine, not in the project. It treats the project as
text files and two shell commands, so the project's language and test framework do not matter.
It has been run against JavaScript and Python projects on macOS.

- **Build caches.** Python bytecode, make and cargo decide what is stale from file timestamps,
  often in whole seconds. A mutant written in the same second as the previous run, at the same
  size, runs the cached original and survives falsely. On Python this happened on every run
  until the runner started moving the file's timestamp forward on each write, which it now
  does. make may print a clock-skew warning because of it, which is harmless.
- **Compiled languages.** Set `validate`, as above. The baseline in the scratch copy is a full
  build, so expect it to be slow once.
- **Projects that break when copied.** A virtualenv holds absolute paths, so link it rather
  than copy it. Tests that call git need `.git` copied. Never link `.git`, since git commands in
  the scratch copy would then act on the real repository. Generated code must be copied, or
  regenerated by the test command.
- **Text.** Files are read as UTF-8. Windows line endings are handled: `find` and `replace`
  written with `\n` are converted to match a file that uses `\r\n`.
- **Windows.** Linked directories use junctions, and a timeout kills the process tree with
  `taskkill /T`. Neither has been run on Windows yet.
- **No Node available.** Port the runner, it is short. Copy the listed paths and link the
  rest. Run the test command and stop if it fails. For each mutant, skip it if its file
  resolves outside the scratch copy, replace the single occurrence of `find`, move the file's timestamp forward, run `validate`, then run the tests
  with a timeout that kills the whole process tree. Restore the file, move its timestamp
  forward again, and count detected over valid.

Most ecosystems also have a mature mutation tool that sweeps generic operators faster than a
text runner: Stryker (JavaScript, TypeScript; Stryker.NET for C#), PIT (Java and the JVM),
mutmut and Cosmic Ray (Python), cargo-mutants (Rust), go-mutesting (Go), Infection (PHP) and
Mull (C and C++). Use one for a broad sweep next to the test-aware round if it is already set
up. It does not replace the blind round, which writes faults from the code's promises rather
than from a fixed list of operators.

## Pitfalls

- Mutating the working tree. Check `git status` is unchanged after a round.
- Counting parse or compile errors as kills. That inflates the score and hides gaps.
- A flaky baseline. Flaky tests make mutants look killed. Run the baseline twice if unsure and
  exclude known-flaky tests from the command.
- Hundreds of generic operator mutants. Fewer, targeted mutants give more signal per minute.
- A mutant quota. Past the decisions in the code, the extra mutants are faults nobody would
  write, and each one that survives asks for a test.
- A test for every killable survivor. Google found 85% of the mutants it first showed
  developers unproductive. Triage decides which survivors earn a test.
- Killing a mutant with an assertion on internal state or call counts. A test coupled to the
  implementation is worse than the survivor.
- Telling the blind subagent about the tests or about your worries.

## Optional: a dedicated subagent in Claude Code

To make the blind round consistent, save `.claude/agents/mutant-writer.md` in the project:

```markdown
---
name: mutant-writer
description: Writes mutants for a blind mutation-testing round from source code only. Never reads or runs tests.
tools: Read, Glob, Grep, Write
---
You write mutants for mutation-testing rounds. The caller's message gives the source-only
directory, target files, promises, previous mutants and the count. Follow the mutant-writing
brief in the caller's message exactly, and reply with the output path and a table.
```

Leaving out Bash stops it from running code. It can still read any path, so the source-only
copy remains the real safeguard.

## Background

- Mutation testing: DeMillo, Lipton and Sayward, ["Hints on test data selection"](https://doi.org/10.1109/C-M.1978.218136) (1978). The
  coupling effect says tests that catch simple faults tend to catch complex ones too.
- Google, ["Practical Mutation Testing at Scale"](https://arxiv.org/abs/2102.11378) (TSE 2021): mutate only changed code during
  review, suppress arid nodes such as logging, and keep few mutants per line. It calls a mutant
  unproductive when it is equivalent, or "detectable, but adding a test for it would not
  improve the test suite". Suppressing those raised the share developers found useful from 15%
  to 89%.
- Meta, ["Mutation-Guided LLM-based Test Generation"](https://arxiv.org/abs/2501.12862) (FSE 2025): mutants written by a language
  model and aimed at a stated concern beat generic operators, and equivalence needs an
  explicit check. Engineers accepted 73% of its tests but judged only 36% relevant to the
  concern.
- Shi, Gyori, Gligoric, Zaytsev and Marinov, ["Balancing trade-offs in test-suite reduction"](https://doi.org/10.1145/2635868.2635921)
  (FSE 2014): a suite reduced to the tests that keep its mutation score loses fault detection
  as the code evolves.
- Google Testing Blog, ["Test Behaviors, Not Methods"](https://testing.googleblog.com/2014/04/testing-on-toilet-test-behaviors-not.html) (2014): one behaviour per test, with as
  many assertions as that behaviour needs.
- Stryker's [mutant states and score definition](https://stryker-mutator.io/docs/mutation-testing-elements/mutant-states-and-metrics/): detected / valid.
