---
name: python-package-audit
description: Audit a Python package or library for behavioral correctness, public API design, tests, typing, packaging, compatibility, robustness, performance, documentation, CI, and release readiness. Use for whole-repository health checks, production-readiness assessments, or requests to find important missing work. Do not trigger for a routine diff review or a narrowly scoped bug fix.
---

# Python Package Audit

Produce an evidence-driven assessment of the package as it exists. Adapt the audit to the package's stated scope, supported environments, maturity, and risk profile; do not impose tools or features merely because other Python projects use them.

## Preserve the audit boundary

Treat the task as non-mutating unless the user explicitly asks for fixes.

- Read applicable instruction files before inspecting the repository.
- Record the initial Git status and preserve all existing changes.
- Do not edit source, tests, documentation, configuration, lockfiles, or Git state during an audit-only task.
- Run existing project commands and create disposable fixtures or virtual environments only in suitable temporary locations.
- Do not install new dependencies, change interpreters, or access external systems without authorization when that would alter the environment or require additional permissions.
- Ask a question only when missing scope or access would materially change the audit. Otherwise, proceed and state bounded assumptions.

If the user requests both an audit and fixes, establish and report the confirmed findings before implementing them. Keep fixes small, independently reviewable, and covered by regression tests.

## Establish the contract

Before judging the implementation, derive the package's intended contract from the README, documentation, examples, changelog, package metadata, public exports, type declarations, and tests.

Identify:

- the supported Python versions, operating systems, and implementation variants;
- the public API and promised compatibility guarantees;
- documented behavior, error handling, limitations, and performance claims;
- the package archetype and relevant attack surface, such as filesystem, parsing, networking, concurrency, serialization, plugins, CLI, or native extensions;
- contradictions between documentation, metadata, tests, and implementation.

Distinguish explicit guarantees from reasonable inference. Evaluate completeness against the project's declared purpose, not an imagined larger product.

## Discover and run the native workflow

Inspect `pyproject.toml` and any lockfiles, tox/nox configuration, Makefile, task runner, CI workflows, contribution guide, and `AGENTS.md` before selecting commands. Prefer the repository's configured workflow over introducing a new tool.

When available and relevant, run:

- the full test suite, then focused tests for suspicious behavior;
- configured formatting and lint checks;
- configured static type checks;
- configured coverage, including branch coverage when the project uses it;
- sdist and wheel builds;
- installation and import from the built wheel in an isolated temporary environment;
- documentation builds or executable README examples;
- the supported environment matrix that can reasonably be exercised locally.

Report the exact command, exit status, and meaningful result. Never translate an unavailable, skipped, or misconfigured check into a pass. Note environmental limitations separately from package defects.

## Audit behavioral correctness

Trace important public operations from input through result and failure behavior. Look for invariant violations, ordering and precedence errors, boundary mistakes, stale state, inconsistent normalization, accidental mutation, resource leaks, nondeterminism, and discrepancies among related APIs.

Use falsification-oriented tests for the highest-risk behavior:

- empty, minimal, boundary, malformed, duplicated, and adversarial inputs;
- positive and negative cases, including expected exceptions;
- interactions among features rather than only isolated happy paths;
- supported platform and path differences;
- repeated calls, state changes, caching, and invalidation;
- concurrency or async cancellation when part of the contract;
- round trips and idempotence where applicable.

Create minimal reproductions outside the repository. When a trustworthy independent oracle exists, use differential testing against it and explain where the comparison is valid. Do not use the implementation under review to generate its own expected results.

For standards-based behavior, test the difficult semantics of the applicable standard rather than producing a generic checklist. Verify current or uncertain claims against primary documentation when external research is available and necessary.

## Review API and implementation quality

Assess:

- public API clarity, naming, defaults, invariants, exception taxonomy, and backwards-compatibility risk;
- type completeness and accuracy, generic behavior, `py.typed` support, and agreement between runtime and declared types;
- module boundaries, coupling, duplicated logic, hidden state, extension points, and maintainability;
- dead or unreachable code, obsolete compatibility branches, and needless complexity;
- resource ownership, context management, cleanup, and predictable failure behavior;
- correct use of standard-library and dependency APIs.

Do not report personal style preferences as defects. Prefer the smallest correction that restores a clear invariant over a broad rewrite.

## Evaluate the tests

Judge test strength, not just count or line coverage. Check whether assertions establish externally observable behavior, whether fixtures are independent and realistic, and whether important combinations and failure paths are exercised.

Look for:

- tests coupled to implementation details;
- expected values derived by the code being tested;
- missing regression tests for known edge cases;
- weak assertions, broad exception matching, and false-positive passes;
- order dependence, shared state, nondeterminism, network dependence, and platform fragility;
- unsupported claims implied by CI or skipped matrix entries;
- important uncovered branches even when aggregate coverage is high.

Treat coverage as evidence, not a target. Do not recommend tests whose only value is increasing a percentage.

## Audit packaging and release readiness

Check the source tree and the built artifacts, not configuration alone.

Review:

- build backend and package discovery;
- project name, version source, metadata, license, README rendering, classifiers, URLs, and dependency declarations;
- Python requirements and environment markers;
- runtime, optional, development, and build dependency separation;
- sdist/wheel contents, importability, package data, type markers, and accidental inclusions or omissions;
- clean-install behavior from the wheel;
- CI coverage of supported Python and operating-system combinations;
- release automation, versioning, changelog, and compatibility policy where appropriate;
- README examples and documented installation commands against the shipped API.

Flag stale dependency bounds or metadata only when there is evidence of user impact. Do not recommend adding release machinery that is disproportionate to the project's size or release frequency.

## Assess robustness, security, and performance proportionally

Build a small threat model from what the package actually processes. Inspect relevant risks such as path escape, symlink behavior, unsafe deserialization, command construction, temporary files, secrets, untrusted input, denial of service, or unsafe network defaults. Require a reachable path and concrete impact before calling something a vulnerability.

For performance:

- identify the likely hot paths and their complexity in terms users care about;
- look for repeated parsing, compilation, traversal, allocation, I/O, or cache invalidation errors;
- distinguish a measured bottleneck from a theoretical opportunity;
- benchmark only when a focused measurement can answer a specific question;
- include correctness and invalidation costs in any caching recommendation.

Prefer simplicity when an optimization has no demonstrated value.

## Report findings for decisions

Lead with findings, ordered by severity. Use these categories consistently:

- **Critical:** credible security compromise, data loss, or a release unusable for its supported audience.
- **High:** common incorrect behavior, broken installation, serious public API/type contract violation, or likely user-facing regression.
- **Medium:** realistic edge-case defect or material test, compatibility, maintenance, or release risk.
- **Low:** limited-impact defect or precise documentation/tooling gap.
- **Opportunity:** optional enhancement whose absence is not a defect.

For each finding include:

- a concise title, severity, and confidence;
- exact file and line references;
- the violated contract or invariant;
- observed evidence, reproduction, or reasoning chain;
- user impact and affected conditions;
- the smallest appropriate correction;
- the regression test that would prove the correction.

Keep confirmed defects, suspected risks, missing tests, design tradeoffs, and optional improvements separate. Merge findings with the same root cause. If validation disproves a suspicion, omit it or record it explicitly as cleared when that information is valuable.

Finish with:

1. an executive summary and repository/contract overview;
2. a validation ledger of commands, results, skips, and environmental blockers;
3. the prioritized findings;
4. focused assessments of tests, types/API, packaging/CI/docs, security/robustness, and performance;
5. a missing-test matrix organized by behavior and risk;
6. a release-readiness and completeness verdict for the stated scope;
7. work that is necessary now, worthwhile soon, and deliberately optional;
8. a small, dependency-aware implementation plan.

State plainly when the package is already complete enough for its declared scope. Do not invent findings, inflate severity, demand maximum coverage, or expand a focused library into a framework merely to make the audit appear substantial.
