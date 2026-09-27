# Verification: before calling it done

## Prove it

- Verify against the real artifact: run the feature, read the stored value, inspect the built
  output. Not a proxy, not a summary, not "it compiles".
- If a check passes suspiciously easily, suspect the check before the system.
- The strongest proof is a script or test that anyone can rerun. Keep its output.
- Report what you verified, how, and what you did not verify. "Not verified" is an acceptable
  answer. Implying that a check ran when it did not is not.

## Tests

- A test calls the code the way its users do and asserts what they observe against a literal
  expected value.
- Before keeping a test, ask whether it would still pass if every function it calls returned
  nothing. If so, it cannot fail for a defect: fix the assertion or delete the test. Tests
  that fail this check:
  - no assertion, or a weak one: only "is defined", "is truthy", "did not throw", "is not
    empty"
  - only assertions that a mock was called, or how often
  - an expected value computed by the code under test
  - an assertion that restates a constant or a config default
  - an assertion on data the test built itself, with the code under test never run
- Expected values come from outside the code: the spec, a hand calculation, an independent
  script. Never run the code and paste its output into the assertion. The one exception is a
  characterization test, which pins what existing code does now before you change it. Use the
  `characterization-testing` skill if installed, and label those tests as pinned behavior.
- Watch a new test fail for the right reason before trusting that it passes.
- Mock only what you cannot run locally: external services, time, randomness. Do not mock
  your own code to make a test easier to write.
- For test-first work, and to check that the tests would catch real bugs, use the
  `tdd-with-mutation-testing` or `mutation-testing` skills if installed.

## Order the work

- Break multi-step work into units that each end in a state you can verify. Check each unit
  before starting the next, instead of batching checks at the end.
- Order commits so each one builds and passes, and the sequence reads as the argument for the
  change.
