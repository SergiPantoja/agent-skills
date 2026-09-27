# Security

Scale this to what the code actually touches. Apply the defaults below everywhere. Before
calling something a vulnerability, find a path by which an attacker could actually reach it.

- Treat anything from outside as untrusted: user input, files, network responses, environment
  variables, and text produced by language models.
- Never build shell commands, SQL, HTML or file paths by joining strings with untrusted input.
  Use argument lists, parameterized queries, the framework's escaping, and path handling that
  checks the resolved result, symlinks included, stays inside the intended directory.
- Do not deserialize untrusted data with formats that can run code, such as pickle, unsafe
  YAML loaders or `eval`.
- Secrets live in the environment or a secret store. Never in code, logs, error messages,
  test fixtures or commits. Check the diff for them before committing.
- Give each component the least access it needs: file permissions, token scopes, network
  reach.
- Keep safe defaults: certificate verification on, timeouts on network calls, limits on input
  size, temporary files created securely.
- Do not log credentials or personal data.
- A new dependency is code you run. Check it is the package you meant (names get
  typosquatted), that it is maintained, and that it comes from the expected source.
