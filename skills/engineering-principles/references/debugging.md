# Debugging and performance

## Find the cause

- Reproduce first. A fix for a bug you have not reproduced is a guess.
- Ask why until you reach the cause, and fix it there. A null check that stops a crash usually
  moves the bug somewhere quieter.
- When stuck, instrument instead of guessing: add logging, read the full error, inspect the
  actual values.
- Once you find the cause, search for the same pattern elsewhere. Fix every instance, or list
  them.
- A workaround that needs a paragraph of comment to justify it means the code is wrong.
- When something fails after a restart or redeploy, suspect persisted state (caches, config,
  lock files, serialized data) before the code.

## When fixes keep failing

- After two fixes built on the same premise have failed, stop fixing. Write the premise down
  and check it: which component actually holds the wrong value or does the unexpected thing?
  Question the premise before a third attempt.

## Performance

- Measure before optimizing, on realistic input, and keep the baseline. Optimize the measured
  bottleneck, not the code that looks slow.
- Report before and after numbers from the same measurement, on the same machine.
- A cache is also a correctness decision. Design its invalidation, and test it.
- When an optimization has no measured benefit, keep the simpler code.
