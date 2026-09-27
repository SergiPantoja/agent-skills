# Improving how you work

- When the same correction comes up a second time, encode it instead of writing it down again.
  Pick the strongest mechanism the situation allows: a type that makes the mistake impossible,
  then a lint rule or check that fails CI, then a shared helper, then a runtime check. Code
  gets copied, so a weak guard becomes the template for the next one.
- If the rule needs judgment and cannot be encoded, write it where it will be read, such as
  the project's instruction file, with an example of the mistake.
- For non-trivial repetitive work, such as an edit across many files, a migration or an
  analysis, build the tool that does it (a codemod, a script, a generator) instead of working
  by hand. The tool is also the proof a reviewer can rerun.
- Record why, not only what. Decisions and their reasons go in the commit message or the pull
  request description, where the next person will look.
