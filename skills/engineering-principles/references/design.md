# Design: before writing code

## Get the data right first

- Choose the core types and data structures before the logic. When the data is right, the
  code that uses it is usually obvious. When it is wrong, every function works around it.
- Model the domain in a structure, not in scattered conditionals. If the same branch on a
  kind, or the same assumption about a shape, appears in several places, it belongs in a type,
  a table or a state machine.
- Make illegal states unrepresentable where the language allows it: a tagged union instead of
  a bag of optional fields, a non-empty list type instead of a runtime check, a start and a
  duration instead of two timestamps that can disagree.
- Give a primitive its own type (a user id, an amount in cents) when mixing it up with another
  value of the same type is a real risk.

## Check the assumptions

- Before building on a fact, check it against the real thing: a file format, a field name, a
  unit, an API response, a library's behavior in the versions you support. Sample the data,
  call the API, run the function, read the dependency's source.
- Keep what you observed apart from what you inferred. A design built on a wrong assumption
  passes its tests and ships the bug.

## Boundaries

- Validate, parse and handle errors where data enters the system: CLI arguments, config,
  files, network, external APIs, user input. Turn raw data into your own types there.
- Inside the system, trust those types. Do not re-validate deep in call chains.
- Keep business logic in pure functions with no framework dependency, so it can be tested
  without the framework. The code around it stays thin and mechanical.
- Do not leak a boundary's representation (a wire format, a database row, a framework object)
  through your own interfaces. Expose domain concepts.

## Errors

- Fail loudly and early. An error that is swallowed, logged and ignored, or replaced by a
  default value turns a crash into wrong data.
- Handle an error only where something meaningful can be done about it. Otherwise let it
  propagate, with context added.
- An error message names what failed, the value involved, and what the caller can do.
- A fallback is a decision. Make it explicit and visible, never an empty catch block.

## Fitting a new requirement into an existing design

- Ask what the design would look like if the requirement had been known from the start. If
  that design is close to the current one, extend it. If it is far, a bolt-on will cost more
  over time than a redesign. Raise it with the user before choosing.
- For a decision with no precedent in the codebase and a high cost of being wrong, sketch two
  or three options and compare them before committing.

## Shared state and repeated runs

- When several actors may write the same file, key, branch or object, remove the sharing
  first: separate files, keys or worktrees. Add locking only when one shared writer is a real
  requirement.
- Make commands and processing steps idempotent where they may run again after a crash or a
  retry. Running them twice converges to the same end state.
