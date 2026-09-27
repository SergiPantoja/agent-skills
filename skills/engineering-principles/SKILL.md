---
name: engineering-principles
description: General engineering principles for writing and changing code in any project, grouped by the moment they matter. Get the data and types right first, validate at boundaries, fail loudly, keep changes small and in scope, fix root causes, handle untrusted input safely, and prove work against the real thing before calling it done. Routes to library-principles when the project is a package others import. Use before designing a change or choosing types, when changing or reviewing code, when adding a dependency or touching untrusted input, when debugging or a fix has failed twice, and before declaring work done.
---

# Engineering principles

Defaults for writing and changing code that hold in most projects. They are grouped by the
moment they matter. Read the group for the situation at hand, not the whole set.

## Always

- Check the real thing. Run the code, read the actual value, inspect the diff. "It compiles",
  a proxy that passed or a summary of what happened is not verification.
- Fix the cause, not the symptom. A guard that silences an error moves the bug somewhere
  quieter.
- Make the smallest change that fully solves the problem, and stay inside the task. Report
  other problems you notice instead of fixing them on the way.
- Follow the conventions of the code around you, even where you would choose differently.
- Validate data where it enters the system, then trust it inside.
- Fail loudly. Never swallow an error or invent a default value to keep going.

## Which group to read

| Situation | Read |
|---|---|
| Before writing code: choosing data structures and types, deciding where validation and logic live, handling errors, fitting a new requirement into an existing design | [references/design.md](references/design.md) |
| Changing code: adding a feature, refactoring, adding a dependency, removing old code, reviewing a diff | [references/changing.md](references/changing.md) |
| Something is broken or slow: a bug, a failing test, a regression, a performance problem | [references/debugging.md](references/debugging.md) |
| Code that handles untrusted input, secrets, files, shell commands, or anything reachable from outside | [references/security.md](references/security.md) |
| Before calling work done: writing or keeping tests, choosing how to verify, ordering commits | [references/verification.md](references/verification.md) |
| The same correction or manual step keeps coming back | [references/working.md](references/working.md) |

Several groups can apply to one task. A new feature usually reads design, then changing, then
verification.

## Libraries and packages

If the project publishes a package or library that other code installs and imports, also use
the `library-principles` skill. It adds rules for the public API, compatibility, deprecation,
dependency ranges and releases, with specifics per language. If it is not installed, remember
that a library's users are callers you cannot see or change: anything they can reach is a
contract.

## When principles pull in different directions

- The project's instructions and the user's explicit requests come first. Everything here is a
  default.
- Correctness and security beat a smaller diff.
- The smallest change is the default. Redesign only when a new requirement breaks an
  assumption the current design rests on, and say so before starting: a redesign is the
  user's call.
- Delete an old API in the same change that migrates its callers only when you can see and
  change every caller. Otherwise it is a public contract.
- Ask before decisions that belong to the user or are hard to undo: public behavior, data
  migrations, deleting data, a new dependency with licensing or security weight. Decide
  reversible details yourself and report them.

## Background

- Most principles here are adapted from the principle skills in
  [pstack](https://github.com/cursor/plugins/tree/main/pstack) (MIT), regrouped by when they
  apply and extended with rules for errors, security, dependencies, performance, scope and
  checking assumptions.
- Alexis King, ["Parse, don't validate"](https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/):
  turn raw input into types that carry what was checked, at the boundary.
- [OWASP Top Ten](https://owasp.org/www-project-top-ten/): the most common classes of web
  application security risk, behind most of the security defaults.
