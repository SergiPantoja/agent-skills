---
name: tdd-with-mutation-testing
description: Builds a feature or bug fix test first, then proves the tests would catch real bugs. Verifies the facts the code depends on, writes a test list from the requirements, turns each item into a test that fails on its assertion, implements the minimum to pass, refactors on green, checks the result against real data, and finishes with a mutation round sized to the change, a small fix gets a quick test-aware round, while new or high-stakes logic adds blind rounds in which a subagent writes mutants from the source alone. Closes only real gaps, then consolidates the tests the round added. Use when implementing a feature, fixing a bug or changing behaviour in code that has, or should have, automated tests.
---

# TDD with mutation testing

Three checks, each covering what the one before cannot:

```
facts -> test list -> (red -> green -> refactor)* -> reality check -> mutation round -> report
```

- Red and green show each test can fail once and that the code passes it.
- The reality check shows the tests model the real inputs, not an imagined version of them.
- The mutation round shows the suite tells the code apart from plausible wrong versions of it.

Use this for behaviour you can state as input and output: calculations, parsing, validation,
state changes, bug fixes. For visual layout, thin glue or configuration, verify by running the
thing and say that is how it was verified. A spike to learn an API is fine. Delete its code
before the first test, and do not keep it as a reference.

## Rules

1. No production code without a failing test that asks for it. A bug fix starts with a test
   that reproduces the bug.
2. Watch every test fail, and fail on its assertion. "Module not found", a syntax error or an
   undefined function is not red. Export a stub that returns an empty value or throws "not
   implemented", and run again until the failure is the comparison the test makes. For a test
   of an error path, use a stub that returns a value: a stub that throws can pass a test that
   only checks that something throws.
3. Expected values come from outside the code: the spec, a hand calculation, an independent
   script. Never run the code and paste its output into an assertion.
4. Test behaviour through the public interface. No assertions on private helpers, internal
   state or call counts, and no snapshot standing in for real assertions.
5. Write the least code that passes. Refactor only on green. Never do both in one step.
6. Never change a test to make the code pass, unless the test is wrong. Then say so and why.
7. Do not write a test that cannot fail for a real reason. It costs upkeep and buys false
   confidence.
8. Show evidence, not claims: the command, and what it printed.

## Workflow

Copy this checklist into your response and tick it off as you go:

```
Feature: <name>
- [ ] 0. Facts verified against the real system
- [ ] 1. Test list written
- [ ] 2. Fixtures designed to expose wrong answers, arithmetic checked independently
- [ ] 3-5. For each item: red on an assertion, green, refactor
- [ ] 6. Result checked against real inputs with an independent recount
- [ ] 7. Mutation round sized to the change: test-aware, then blind (subagent) if the size calls
       for it, gaps closed, added tests consolidated
- [ ] 8. Report with evidence
```

### 0. Verify the facts

Before the first test, check every assumption the code will rest on: file formats, field
names, units, API responses, library behaviour across the versions you support. Read the real
thing. Sample the data, call the API, run the library function, read the dependency's source.
Keep what you observed separate from what you reasoned. A test built on a wrong assumption
passes and ships the bug.

Examples of what this step catches:
- a price feed holding one entry priced per session rather than per token, which a planned
  "every entry has a positive token price" check would have rejected on every run
- a runtime that reports the same timeout under two different error names depending on its
  version
- an ordering described as always true that was false for 2 records in 1,154

### 1. Test list

List the behaviours, edge cases, error paths and invariants from the requirements, one line
each, before writing any test. Keep implementation design out of the list. The list defines
done: add to it as you learn, cross items off as they pass.

Put first the invariants whose violation gives a believable wrong result, such as a wrong
total or a wrong permission. A crash announces itself. A plausible wrong number does not.

### 2. Fixtures that expose wrong answers

- Small, hand-written, shaped like the real data.
- One fixture can carry several awkward cases at once, as long as each is identifiable.
- Pick values so each mistake gives a different wrong answer. Powers of two for quantities
  that get summed mean any wrongly included or missing item changes the total uniquely.
- Include the decoys the code must ignore: other record types, mirrored or running-total
  copies of a value, entries from the wrong source.
- Check the fixture's own arithmetic with a separate script, ideally in another language,
  before any test relies on it.

### 3-5. Red, green, refactor

For one item at a time:

- **Red.** Write the test. Run it. See it fail on the assertion with the message you expected.
  If it passes, either the behaviour already exists (note it) or the test does not test what
  you think (fix the test). Several tests over one shared fixture may be written together,
  but each must still be seen failing on its own assertion.
- **Green.** The simplest code that passes this test and every earlier one. Run the full suite.
  Nothing speculative: code without a test is untested by definition.
- **Refactor.** Only on green. Names, duplication, structure. Run the suite after each step.
  Stop at what this change needs. Duplication is a hint, not a command.

### 6. Check against reality

Unit tests check the code against your model of the world. Now run it on real inputs and check
invariants that do not require knowing the answer in advance:

- totals reconcile with a total the source provides independently
- parts sum to the whole, and buckets add up to the period they divide
- counts before and after filtering or deduplication add up
- an independent implementation, such as a short script in another language, gets the same
  numbers

Two implementations agreeing is evidence. One implementation matching a number copied from a
document is not, because that number goes stale and someone "fixes" correct code to match it.

### 7. Mutation round

Green tests show the code passes them, not that they would catch a bug. A mutant is one small
deliberate bug. Apply mutants to a scratch copy, one at a time, and run the suite. A mutant no
test notices has survived and marks behaviour nobody checks.

Rules for the round:
- Never mutate the working tree. The real repository is only read.
- One mutant at a time. Two bugs at once can mask each other.
- The suite passes on the unmodified copy first, or every mutant looks killed.
- A mutant is killed only when a test fails. An error the mutated code throws inside a test
  counts as a failure. One that stops the code from parsing or compiling is invalid and does
  not count. One that hangs the suite counts as detected (timeout), but look at why.
- Mutate code that decides behaviour. Skip logging, comments and message wording.
- A survivor is information, not a failure. Triage it before writing anything.
- Never weaken, skip or delete a test to improve a round.

**7a. Size and scope.** Size the round to the change first. A full round costs a subagent and
several suite runs per mutant, which a one-line fix does not repay.

| Size | The change | Rounds |
|---|---|---|
| None | Changes no behaviour: renames, formatting, comments, docs, or a change a type or compile check fully covers | No round. Say so, and why, in the report. |
| Small | A fix or change inside one function or a few lines of logic, off the high-stakes paths below | Test-aware round only (7c), 2 to 8 mutants: one per new or changed test and one per promise |
| Standard | New logic, a new feature, several functions, or any change to parsing, calculations or state transitions | Test-aware round, then one blind round. A second blind round only if the first found a gap. |
| High stakes | Money, permissions or authentication, data loss or migrations, security boundaries, concurrency, or anything hard to undo once shipped | Test-aware round, then blind rounds until one finds no gap, at most three |

Between two sizes, pick the larger. The user can ask for any other size. Record the size and
the reason for it.

Mutate the changed code and the code whose behaviour it affects. Reuse the test
list's promises as the targets. Budget 10 to 30 mutants per round, at most two per line,
spread in proportion to how much decision-making each file holds, not its line count. The
budget is a ceiling, not a target. A round that must reach a number fills the rest with faults
nobody would write, and each one that survives asks for a test.

**7b. Runner and baseline.** The runner is `scripts/run-mutants.mjs` in this skill's directory
(Node 18 or newer, no dependencies, any project language). Run it from there; do not copy it
into the project. Write its config in a scratch directory outside the repository, and keep the
mutants files there too:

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

`copy` is everything the tests need, `link` is large directories to symlink rather than copy.
Linked paths are never mutated: the runner skips any mutant whose file resolves outside the
scratch copy. `test` exits 0 on pass. Narrow it to the affected tests if the full suite is
slow, and use the same command for the baseline. `validate` runs after each mutation, with
`{file}` replaced by the mutated file's path where the command needs one. **It is required for
compiled or type-checked languages.** Without it, a mutant that does not compile fails the test
command and is counted as killed. Use the compile or type check (`cargo check`, `go build ./...`, `npx tsc --noEmit`,
`mvn -q compile`, `dotnet build`), or a syntax check for interpreted languages
(`python -m py_compile {file}`, `node --check {file}`, `ruby -c {file}`). Set `timeoutMs` to
about ten times the baseline duration. Mutants are a JSON array:

```json
[
  { "id": "B1", "file": "src/cart.js", "category": "boundary", "consequence": "wrong result",
    "find": "if (quantity > limit)", "replace": "if (quantity >= limit)",
    "rationale": "an order of exactly the limit would be refused" }
]
```

`find` must occur exactly once in the file. `rationale` names the observable change and an
input that shows it. `consequence` says what a user would see if the mutant shipped. The
runner ignores it and copies it into the results.

Run `node <skill-dir>/scripts/run-mutants.mjs config.json mutants.json`. It checks the
baseline, applies each mutant, and writes `mutants.results.json`. Statuses: `killed` and
`timeout` are detected, `survived` is not, `invalid` and `not-applied` do not count.
`not-applied` means `find` did not occur exactly once, or the file is missing or outside the
scratch copy, so fix the mutant. Score is detected / (detected + survived). It describes the
round and is not a target.

A flaky baseline makes mutants look killed. Run it twice if unsure and exclude known-flaky
tests from the command. After each round, check `git status` is unchanged.

Portability. The runner needs Node 18 or newer on the machine, not in the project. It treats
the project as text files and two shell commands, so the language and test framework do not
matter. It has been run against JavaScript and Python projects on macOS.

- **Build caches.** Python bytecode, make and cargo decide staleness from file timestamps,
  often in whole seconds. A mutant written in the same second as the previous run, at the same
  size, runs the cached original and survives falsely. On Python this happened on every run
  until the runner started moving the file's timestamp forward on each write, which it now
  does. make may print a harmless clock-skew warning because of it.
- **Compiled languages.** Set `validate`. The baseline in the scratch copy is a full build.
- **Projects that break when copied.** Link a virtualenv rather than copy it, since it holds
  absolute paths. Copy `.git` if tests call git, and never link it, since git commands in the
  scratch copy would act on the real repository. Copy generated code or regenerate it in the
  test command.
- **Text.** Files are read as UTF-8. `find` and `replace` written with `\n` are converted to
  match a file with Windows line endings.
- **Windows.** Junctions for linked directories and `taskkill /T` on timeout are implemented
  but have not been run on Windows yet.
- **No Node available.** Port the runner: copy and link, check the baseline, then per mutant
  skip it if its file resolves outside the scratch copy, replace the single `find`, move the timestamp forward, validate, test with a timeout that
  kills the process tree, restore and move the timestamp forward again.

Mature tools sweep generic operators faster: Stryker (JavaScript, TypeScript; Stryker.NET for
C#), PIT (JVM), mutmut and Cosmic Ray (Python), cargo-mutants (Rust), go-mutesting (Go),
Infection (PHP), Mull (C and C++). Use one next to the test-aware round if it is already set
up. None replaces the blind round, which writes faults from the code's promises.

**7c. Test-aware round (you).** For each new or changed test, write a mutant that should break
it, derived from what the test is for. Add one mutant per promise. Check that the killing test
is the intended one, since the results name it. A test nothing can break, or that only ever
fails along with everything else, may assert nothing specific. This round is biased, because the tests' author picks the mutants. It shows the tests
are sensitive, not that they are complete.

**7d. Blind round (subagent, Standard and High stakes).** You cannot find what you forgot to test. A subagent that never
saw the tests can. Build the blindness into its inputs:

1. Copy the target files, whatever they import, and the spec or design notes into a new
   scratch directory. No test files, fixtures or test helpers. List it to confirm.
2. Spawn one subagent with the brief below. Do not mention test names, what the tests cover,
   or your own worries. That is the bias this round exists to remove.
3. It writes `mutants.json` and stops. You run the runner against the real project.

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

**7e. Triage every survivor.**

| Class | How to recognise it | Action |
|---|---|---|
| Equivalent | No input can tell mutant and original apart, for example `>` versus `>=` where equality cannot occur, or two independent statements reordered | Record it with the reason. No test. |
| Cosmetic | Changes only log text, wording or speed | Record it. No test unless the text is a contract, such as CLI output or an API error body. |
| Unproductive | A test could kill it but would not improve the suite. Examples are a test that would pin an arbitrary constant rather than a promise, a test of output that only feeds diagnostics or that every normal run shows, since running the code checks that, and a fault nobody would plausibly write whose only effect is a reported count, not a result | Record it with the reason. No test. Never for a mutant that breaks a promise from the test list. |
| Gap | Changes behaviour for an input the code must handle | Close it (7f). |
| Undecided | Changes behaviour nobody has decided | Ask the human or settle it in the spec, then treat it as a gap or equivalent. |

An equivalence claim needs a written reason. If you cannot give one, try to write the test.
If the test proves impossible, it was equivalent.

Glance at the kills too. A mutant killed only by one broad end-to-end test means the behaviour
has no focused test. Note it. Add a focused test only if the behaviour is on the test list.

**7f. Close each gap.** First look for an existing test of the same behaviour. One more
assertion or one more input there is better than a new test that repeats its setup. Write or
extend the test for the behaviour in the rationale, with an independently derived expected
value. Apply that mutant alone (a one-entry mutants file) and watch the test fail on its assertion, or on the error the
mutated code throws. A missing import is not a failure.
Run it against the real code and watch it pass. Rerun the whole list, since the test may kill
other survivors. The mutant is the red step: a test that passes against it closed nothing.

**7g. Repeat** with a fresh subagent per round, passing summaries of every mutant tried so
far. Stop when a round yields no gap, or at the limit for the size from 7a: one extra blind
round for Standard, three blind rounds in total for High stakes. Unproductive survivors do not
count as gaps. A reviewer asked to find gaps will always report some, and equivalent mutants
make 100% unreachable, so triage instead of chasing the score.

**7h. Consolidate.** A round closes one gap at a time, so it tends to leave several small tests
where one would do. Before reporting, read the tests the rounds added as a set.

- Merge tests that check one behaviour on the same input into one test. Several assertions are
  fine when they check that one behaviour.
- Turn a near-copy of an existing test into another input of that test.
- For each new test, list the mutants no other test kills. The `detail` of each killed mutant
  in `mutants.results.json` holds the failing lines, which name the tests it broke. A test with
  no unique kill is a candidate to merge or drop.
- Decide each candidate by what it protects, not by the count. A suite cut to the minimum that
  kills every mutant catches fewer real faults as the code changes.
- Rerun the whole mutant list. No gap may reopen.

### 8. Report

State what changed and why, the evidence (commands and their output), what is still
unverified, and the mutation table:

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

Keep explanations in the report and the commit message, and put the mutation numbers in the
commit message body. Code comments stay for what is not obvious from the code.

## Agent usage

- One subagent role: the blind mutant writer in 7d. It needs a fresh context and no sight of
  the tests, which is the whole point of the round.
- Optional: a fresh-context reviewer for a large diff, told to report only gaps that affect
  correctness or the stated requirements.
- Do not hand the test list, fixtures, tests or implementation to subagents. They depend on
  the same context and decisions, and splitting them loses both.

In Claude Code, the blind writer can be a project subagent in `.claude/agents/mutant-writer.md`
with `tools: Read, Glob, Grep, Write` (no Bash, so it cannot run code) and a body telling it
to follow the brief in the caller's message. The source-only copy is still the real safeguard,
since Read can open any path.

## Rationalisations to reject

| Thought | Reality |
|---|---|
| "Too simple to test." | Simple code breaks too, and then the test is short. |
| "I'll add tests after." | Tests written after pass on the first run and prove nothing about their ability to fail. |
| "It passed first time, so it's fine." | It may test nothing. Break the code and see. |
| "I know the output, I'll paste it in." | Then the test encodes whatever the code does, bug included. |
| "The test-aware round scored 100%." | That measures sensitivity. Only the blind round measures completeness. |
| "This survivor is probably equivalent." | Write down why no input distinguishes them, or write the test. |
| "A quick assert on internals will kill it." | A test coupled to the implementation is worse than the survivor. |
| "Every surviving mutant needs a test." | Only gaps do. An unproductive survivor gets a written reason, not a test. |
| "It's a small fix, skip the mutation round." | Size it (7a). Only a change with no behaviour skips the round. A small fix still gets the test-aware round. |
| "More mutants make a better round." | Past the decisions in the code, the extra mutants are padding, and each survivor asks for a test. |

## Background

- Kent Beck, ["Canon TDD"](https://newsletter.kentbeck.com/p/canon-tdd): test list, one test at a time, make it pass, optionally refactor,
  repeat. Named mistakes include copying computed values into expected values and mixing
  refactoring into making a test pass.
- Mutation testing: DeMillo, Lipton and Sayward, ["Hints on test data selection"](https://doi.org/10.1109/C-M.1978.218136) (1978). Google, ["Practical Mutation Testing at
  Scale"](https://arxiv.org/abs/2102.11378) (TSE 2021): mutate changed code only and skip arid code. It calls a mutant
  unproductive when it is equivalent, or "detectable, but adding a test for it would not
  improve the test suite", and suppressing those raised the share developers found useful from
  15% to 89%. Meta, ["Mutation-Guided LLM-based Test Generation"](https://arxiv.org/abs/2501.12862) (FSE 2025): mutants aimed at a
  stated concern, with an explicit equivalence check. Engineers accepted 73% of its tests but
  judged only 36% relevant to the concern.
- Shi, Gyori, Gligoric, Zaytsev and Marinov, ["Balancing trade-offs in test-suite reduction"](https://doi.org/10.1145/2635868.2635921)
  (FSE 2014): a suite reduced to the tests that keep its mutation score loses fault detection
  as the code evolves. Google Testing Blog, ["Test Behaviors, Not Methods"](https://testing.googleblog.com/2014/04/testing-on-toilet-test-behaviors-not.html) (2014): one behaviour
  per test, with as many assertions as that behaviour needs.
- [Claude Code best practices](https://code.claude.com/docs/en/best-practices): give the agent a check it can run, and use a fresh-context
  subagent for an independent verdict, triaging its findings instead of chasing all of them.
