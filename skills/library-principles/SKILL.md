---
name: library-principles
description: Add-on to engineering-principles for code that other projects install and import, such as packages and libraries in Python, JavaScript or TypeScript. Treats the public API as a contract, and covers semantic versioning and deprecation, errors as part of the API, side effects on import, dependency ranges, supported environments and checking the published artifact, with a reference file per language. Use when designing, changing, reviewing or releasing a library or package, when changing anything it exports, or when adding or updating one of its dependencies.
---

# Library principles

A library's callers are code you cannot see, run or change. Every rule here follows from that.

This skill adds to `engineering-principles`, which holds the general rules. Use both when the
project is a library or package. To audit a whole existing Python package, use
`python-package-audit` if installed.

## Language specifics

| Ecosystem | Read |
|---|---|
| Python | [references/python.md](references/python.md) |
| JavaScript and TypeScript (npm) | [references/javascript.md](references/javascript.md) |

For another ecosystem, apply the rules below and look up its equivalents: how it declares the
public surface, marks deprecation, expresses version ranges, and builds and checks the
published artifact.

## The public API is a contract

- Know exactly what is public: everything exported, documented, or reachable without an
  internal marker such as a leading underscore or an internal path. Users import whatever they
  can reach, so keep the reachable surface as small as the documented one.
- Public means more than signatures: return types, exception types, default values, side
  effects, ordering, output formats, and performance that users rely on.
- Before changing anything public, decide whether the change breaks callers. If unsure, treat
  it as breaking.
- Design for callers: clear names, few required arguments, options passed by name, safe
  defaults, and no mutation of the caller's inputs.
- Keep the surface small. Adding a public name is cheap. Removing one takes a major release.
- Undocumented behavior that users depend on becomes contract anyway. Document every public
  name: behavior, parameters, return value, errors, and an example.

## Versioning and deprecation

- Follow semantic versioning: breaking changes in a major release, features in a minor one,
  fixes in a patch. Before 1.0, say in the docs what a minor release may break.
- Never remove or change public behavior without a deprecation period. Warn at runtime and in
  the docs, name the replacement and the version that will remove the old API, and keep it
  working for at least one minor release, or longer if the project states a longer policy.
- Record every user-visible change in the changelog: added, changed, deprecated, removed,
  fixed, security.
- The engineering-principles rule "migrate every caller, then delete the old API" applies only
  to internal code. Public APIs go through deprecation.

## Errors

- Exceptions and error codes are API. Raise specific, documented error types, and give the
  library a base error type that callers can catch.
- Validate arguments at the public entry points, with messages that name the argument and the
  accepted values. Internal functions trust them.
- Never exit the process, print to standard output, or swallow an error on the caller's
  behalf. The application decides what to do.

## Side effects and global state

- Importing the library does nothing observable: no network calls, no file writes, no logging
  setup, no patching.
- Do not configure logging, change global warning filters, patch built-ins or prototypes, or
  change process-wide settings. Emit through the ecosystem's standard logging and warning
  mechanisms and let the application configure them.
- Avoid module-level mutable state. If a cache or registry is needed, make it explicit and
  resettable.
- Thread and async safety are part of the contract. State which objects and calls are safe to
  share.

## Dependencies

- Every dependency becomes your users' dependency, and its version range constrains their
  whole environment.
- Allow the widest range you have tested: the lowest version you support as a lower bound,
  and no upper bound unless a known incompatibility requires one.
- Never pin exact versions. The lockfile is for the library's own development and CI;
  consumers never see it.
- Make heavy or niche dependencies optional when only part of the library needs them.
- Test against the lowest supported dependency versions as well as the latest, when feasible.

## Supported environments

- State the supported runtime versions and platforms in the package metadata, and test that
  matrix in CI. A supported version CI never runs is a guess.
- Drop end-of-life runtime versions deliberately: in a minor or major release according to
  the project's policy, noted in the changelog.

## Packaging and release

- Check the artifact you publish, not the source tree: build it, list its contents, install it
  into a clean environment, import it and run a smoke test.
- Ship what users need and nothing else: license, type information and runtime data files in;
  tests, fixtures, secrets, caches and large data out.
- Keep one source of truth for the version.
- Keep README examples runnable and run them in CI. They are the first API users see.

## Background

- [Semantic Versioning](https://semver.org/) and [Keep a Changelog](https://keepachangelog.com/).
- [Python Packaging User Guide](https://packaging.python.org/) and the Node.js
  [packages documentation](https://nodejs.org/api/packages.html).
