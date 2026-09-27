# Python libraries

## Public surface

- Mark internals with a leading underscore on modules and names (`_parsing.py`, `_helper`).
  Users treat everything else they can import as public.
- Define `__all__` in public modules and re-export the public API from the package root, so
  users import from one stable place.
- Type the public API and ship the `py.typed` marker file (PEP 561) so type checkers use the
  hints. Check that the hints match runtime behavior.
- Make options keyword-only (`def fetch(url, *, timeout=10)`), so adding or reordering options
  does not break callers.
- Never use a mutable default argument.

## Deprecation

- Warn with `warnings.warn("old() is deprecated, use new()", DeprecationWarning, stacklevel=2)`
  so the warning points at the caller's line.
- `DeprecationWarning` is hidden by default outside `__main__`, and most users only see it
  when their test runner shows it. Also announce the deprecation in the changelog and the
  docs.
- On Python 3.13 and newer, the `@warnings.deprecated` decorator (PEP 702) also flags the call
  for type checkers. `typing_extensions.deprecated` provides it on older versions.

## Errors

- Define a base exception for the package, such as `class MyLibError(Exception)`, and derive
  the specific errors from it. Where a built-in exception fits, inherit from both
  (`class InvalidRange(MyLibError, ValueError)`), so existing `except ValueError` code keeps
  working.
- Chain exceptions when wrapping one: `raise MyLibError("...") from err`.

## Side effects

- Log with `logging.getLogger(__name__)` in each module. Never call `logging.basicConfig()`,
  add handlers other than a `NullHandler`, or change the root logger. See "Configuring Logging
  for a Library" in the Python logging HOWTO.
- No `print` for diagnostics, and no `sys.exit` outside a command-line entry point.
- Keep import cheap: no work at import time. Import heavy optional dependencies inside the
  functions that need them, and raise a clear error naming the extra to install when one is
  missing.

## Metadata and dependencies

- Declare metadata in `pyproject.toml` under `[project]` (PEP 621), with a standard build
  backend.
- Set `requires-python` to the versions CI tests.
- Give runtime dependencies lower bounds (`>=`), no upper caps unless a known break requires
  one, and never `==` pins. Put optional features in `[project.optional-dependencies]`
  extras.
- Keep development tools out of runtime dependencies: use dependency groups (PEP 735,
  `[dependency-groups]`) or the project's existing tooling.
- Keep the version in one place (static in `pyproject.toml`, or derived by the build backend
  from the VCS). Read it at runtime with `importlib.metadata.version("dist-name")` instead of
  duplicating it.

## Checking the artifact

- Use a `src/` layout, so tests run against the installed package, not the source directory
  by accident.
- Build with `python -m build`, list the sdist and wheel contents, then install the wheel into
  a fresh virtual environment and import it from outside the source tree.
- Run `twine check dist/*` to catch metadata that will not render on PyPI.
- In CI, test the oldest and newest supported Python versions, and the lowest allowed
  dependency versions as well as the latest. For example, uv resolves the lowest ones with
  `--resolution lowest-direct`.
