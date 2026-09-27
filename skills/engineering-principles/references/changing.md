# Changing code

## Scope

- Do what was asked. Report unrelated problems you find instead of fixing them in the same
  change, unless they block the task.
- Make the smallest change that fully solves the problem. Fewer lines beat elegant
  boilerplate.
- Remove before you add: delete dead code, unused parameters and redundant checks first, then
  build on the simpler base.
- No speculative code: no options, hooks, layers or validators for needs nobody has shown.

- Before changing code that has no tests, or whose tests would not catch the change, pin its
  current behavior first. Use the `characterization-testing` skill if installed.

## Fit in

- Read the surrounding code before writing. Match its naming, structure, error handling, test
  style and comment density.
- Reuse the project's helpers and existing dependencies before writing your own or adding a
  new one.
- Put each decision in one place. If the same choice is made in several places, give it one
  source of truth and pass the result along.

## Readability

- Count what a reader must trace: the layers between a question and its answer, and the
  mutable state they must keep in mind. Reduce both.
- Inline wrappers with one caller and adapters with one implementation. A layer earns its
  place when it hides a real decision.
- Prefer returned values over mutation, locals over fields, fields over module state, and
  module state over globals. Derive a value instead of keeping a copy in sync.
- If a new value has to be threaded through many layers, look for a more direct path first.
- Comments say why, and only what the code cannot. The explanation of a change belongs in the
  commit message.

## Dependencies

- Prefer the standard library, then a dependency the project already has. A new dependency
  needs a reason: what it saves, how well it is maintained, its license, its size and what it
  pulls in.
- Declare and pin versions the way the project already does. For a library, see the
  `library-principles` skill.

## Removing old code

- When you replace an internal API, migrate every caller and delete the old one in the same
  change or series. Compatibility layers for callers you control only postpone the work.
- In a planned migration with clear phases, go straight to the target design. Do not spend
  effort keeping throwaway intermediate states smooth.
- This applies only to callers you can see and change. Anything used outside the repository
  is a public contract.
