---
name: characterization-testing
description: Puts untested or poorly tested existing code under test before changing it, by recording what the code does now rather than what it should do. Finds the change points and a seam to test through, controls time, randomness and I/O, pins current behavior on realistic inputs (with golden-master files for large outputs), checks the tests fail when the code changes, and triages every surprising result as a bug, a contract or undecided instead of fixing it silently. Then makes the change and shows exactly which behaviors moved. Use before refactoring, fixing or extending legacy code that has no tests or whose tests would not catch a change, and when asked to add tests to existing code.
---

# Characterization testing

A characterization test records what the code does now, not what it should do. It is a safety
net for changing code nobody fully understands: if a change alters behavior you did not mean
to alter, a test fails and tells you which one.

This is the one place where recording the code's own output as the expected value is correct.
Elsewhere that rule holds: a test whose expected value came from the code encodes whatever the
code does, bugs included. Here that is the point. So these tests must say they pin current
behavior, and must never be mistaken for a specification.

For new behavior, use test-first development instead, for example the
`tdd-with-mutation-testing` skill if installed. This skill covers the code that already
exists around it.

## Rules

1. Pin before you change. Do not change the behavior of the code under test until the tests
   around the change points pass on the unchanged code.
2. Recorded values only in characterization tests. Label every one: a name, marker, directory
   or comment that says it pins current behavior.
3. Never fix a surprise silently. Triage it (step 6). A bug fixed on the way breaks whoever
   relied on it and hides the change inside the refactor.
4. Seam-making edits are small, mechanical and behavior-preserving, and you list each one. No
   other refactoring until the net exists.
5. The tests are deterministic. They pass twice in a row and in a different order before you
   rely on them.
6. Pin only what the change touches: its change points and what depends on them. Not the whole
   codebase.
7. Real inputs make the best cases, but never commit secrets or personal data. Anonymize them
   first.

## Workflow

Copy this checklist into your response and tick it off as you go:

```
Characterization:
- [ ] 1. Change points and the effects to observe
- [ ] 2. A seam to test through (minimal edits, listed)
- [ ] 3. Time, randomness and I/O under control
- [ ] 4. Realistic inputs that reach every branch of the change points
- [ ] 5. Current behavior recorded, and the net shown to fail when the code changes
- [ ] 6. Every surprise triaged: bug, contract or undecided
- [ ] 7. Change made, every moved behavior explained
- [ ] 8. Pinned tests upgraded where the behavior is now understood
- [ ] 9. Report
```

### 1. Change points and effects

Name the functions or modules the task will edit. Then trace where their effects become
visible: return values, raised errors, writes to files or databases, messages sent, output
printed, calls to other systems. The tests observe those effects. An effect nobody observes is
a behavior the change can break unnoticed.

Read the existing tests for this code first. Keep the ones that already pin behavior, and note
which effects they miss.

### 2. Find or make a seam

A seam is a place where a test can call the code, or replace one of its dependencies, without
editing the code under test. Use the least invasive seam that works:

| Seam | When |
|---|---|
| Call it directly | The function or class is importable and takes its inputs as arguments |
| Pass the dependency in | It reaches for a clock, a database or a client. Add a parameter whose default keeps the current behavior. |
| Wrap the external call | It calls a library or service inline. Move that call into a small function the test can replace. |
| Replace it at import | The language allows substituting a module or global in tests. Use it only when an edit is riskier. |
| Test from outside | Nothing inside is reachable. Drive it through its CLI, HTTP interface or files, and observe the output. |

When the code needs an edit to create a seam, make only mechanical, behavior-preserving edits:
extract a function, add a parameter with a default, wrap a call. Use the editor's automated
refactoring if there is one. List each edit for the report, and run whatever checks exist
after each one.

### 3. Control what varies

A characterization test that is flaky is worse than none, since every failure is then noise.

- **Time.** Freeze or inject the clock. Pin the time zone.
- **Randomness.** Seed it, or inject the generator.
- **Network and external services.** Replace them at the seam with a fake that returns
  recorded responses.
- **Files.** Use a temporary directory per test.
- **Environment.** Set the variables and locale the code reads.
- **Ordering.** Compare unordered collections as sets or sorted.
- **Floating point.** Compare with a tolerance that matches the domain.
- **Volatile fields.** Replace generated ids, timestamps and paths with placeholders before
  comparing.

### 4. Choose the inputs

- Start from real inputs: production-like data, historical cases, the examples in bug
  reports, anonymized as needed.
- Add boundaries and oddities: empty, zero, negative, very large, missing fields, duplicates,
  invalid values.
- Measure branch coverage of the change points only, and add inputs until every branch there
  is reached. Here coverage is the right tool: it shows which paths are pinned. It says nothing
  about whether they are right.

### 5. Record the behavior

- Write each test with a placeholder expected value, run it, and replace the placeholder with
  the actual result. Name the test after the behavior you observed.
- For large or structured output, record a golden master: the output for every input, written
  to files in the repository and compared on every run. Update it only with an explicit command
  or flag, never automatically, and review every change to it like code.
- Pin errors too: the error type and the parts of the message callers could depend on.
- Pin side effects: what was written, sent or called, with its content.

Then prove the net catches change. Break each change point on purpose, one at a time, for
example by inverting a condition or changing a constant, and watch a test fail. For a larger
net, run a test-aware round with the `mutation-testing` skill instead. A net that does not fail
when the code changes is not a net. Finally, run the suite twice and in a different order.

### 6. Triage every surprise

Recorded values that look wrong are findings, not noise.

| Class | How to recognise it | Action |
|---|---|---|
| Bug | Clearly wrong, and nothing depends on it | Keep it pinned as it is and mark it: "pins current buggy behavior, see <issue>". Fix it later as its own change, updating that pin in the same commit. |
| Contract | Odd, but callers, stored data or users rely on it | Keep it. Rename the test after the behavior, so the next reader knows it is intended. |
| Undecided | Nothing says which behavior is right | Ask the user. Give the input, the output and why it looks wrong. |

### 7. Make the change

Run the net after each step of the change. Every failing test is a behavior that moved:

- **Intended:** update the expected value in the same commit, and say why in the commit
  message.
- **Unintended:** the change is wrong. Fix the change, not the test.

Keep refactoring and behavior changes in separate commits. A refactor moves no pinned value.

### 8. Upgrade the tests

As the change clarifies what the code is meant to do, turn pinned tests into real behavior
tests: an expected value derived independently, and a name that states the rule. Delete a
golden master once focused tests cover what it pinned. Leave the rest labeled as
characterization, so nobody mistakes them for a specification.

### 9. Report

```
Characterization: <scope>
Change points: <functions or modules>
Seams added: <each edit, or "none">
Controlled: <time, randomness, I/O, ordering>
Pinned: <n> tests, <n> golden files; branch coverage of change points <n>%
Net checked: <how it was shown to fail when the code changed>
Surprises: <input -> output, class, action or question>
Moved by the change: <behavior, intended or not, and why>
Not pinned: <effects or paths still uncovered, and why>
```

## Pitfalls

- Refactoring before the net exists. The first test must run against the code as it was.
- A golden master that updates itself. It then approves every change, bugs included.
- Output compared without normalizing timestamps, ids or ordering. The net turns flaky and
  gets ignored.
- Mocking so much that the tests pin the mocks rather than the code.
- Fixing a bug found while pinning in the same commit as the refactor.
- Pinning the whole codebase. Pin what the change touches.
- Leaving pinned tests unlabeled, so they later read as the specification.
- Committing real customer data as fixtures.

## Background

- Michael Feathers, *Working Effectively with Legacy Code* (2004): characterization tests, seams,
  and the legacy code change algorithm (identify change points, find test points, break
  dependencies, write tests, then make changes and refactor).
- Michael Feathers, ["Characterization Testing"](https://michaelfeathers.silvrback.com/characterization-testing)
  (2016): document the system's actual behavior, not the behavior you wish it had. Start from
  a placeholder expected value and replace it with what the code produces.
- [Approval Tests](https://approvaltests.com/): libraries in many languages for recording and
  reviewing golden-master output.
