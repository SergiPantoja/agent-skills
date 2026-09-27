# JavaScript and TypeScript libraries (npm)

## Public surface

- Declare entry points with the `exports` field in `package.json`. Only the listed subpaths
  can be imported, which keeps internals private. Adding `exports` to a package that did not
  have it, or removing a subpath, breaks callers.
- Put the `types` condition first in each export entry, and ship declaration files for every
  entry point. For TypeScript sources, generate them with the compiler instead of writing them
  by hand.
- Take options as one object parameter, so adding an option does not break callers.
- Do not extend built-in prototypes, add globals, or ship polyfills that change the
  environment.

## Module format and runtimes

- Prefer ES modules (`"type": "module"`). If you also ship CommonJS, use conditional exports
  (`import` and `require`) and watch for the dual package hazard: the package loaded twice,
  with two copies of any module state.
- Set `engines.node` to the Node versions CI tests, and state any other runtimes you support
  (browsers, Deno, Bun, edge). Keep Node-only built-ins out of code meant for browsers, or
  split them behind conditional exports.
- Set `"sideEffects": false` only if importing every file really has no side effects. Bundlers
  rely on it to drop unused code.

## Deprecation

- Mark deprecated APIs with the JSDoc `@deprecated` tag, so editors strike them through.
- In Node, also warn once at runtime:
  `process.emitWarning(message, { type: 'DeprecationWarning', code: 'MYLIB_DEP001' })`. In
  browser code, warn once with `console.warn`.
- Use `npm deprecate` to flag published versions with a serious bug.

## Errors

- Throw `Error` subclasses with a stable `name` and a `code` property that callers can check.
  Never throw strings or plain objects.
- When wrapping an error, pass the original as the cause: `new MyLibError(message, { cause })`.

## Dependencies

- `dependencies` for what runs at runtime, `devDependencies` for build and test tools, and
  `peerDependencies` for what the host application provides and must share one copy of, such
  as a framework or a plugin host.
- Use caret ranges for dependencies. Give peer dependencies a range covering every major
  version you test.
- Your lockfile is not published and does not apply to users. Also run CI on a fresh install
  that resolves the latest allowed versions.

## Checking the artifact

- Control what is published with the `files` field, and check it with `npm pack --dry-run`.
- Run `publint` and `@arethetypeswrong/cli` (`attw --pack`) to catch broken exports and type
  resolution.
- Install the packed tarball into a scratch project and import it the way users will: as an
  ES module, and with `require` if you support CommonJS.
