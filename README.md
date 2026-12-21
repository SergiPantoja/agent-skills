# Agent Skills

Agent Skills I use for software engineering work with coding agents: testing, design direction, session handoffs and package audits. The Skills section lists the ones I wrote. The rest of this page is a curated list of other people's skills and the workflows that combine them.

## Install

Each skill is a folder with a `SKILL.md`, plus `references/` or `scripts/` where it needs them. Copy the folders you want into your agent's skills directory, for example `~/.claude/skills/` for Claude Code in every project, or `.claude/skills/` inside one project. The `agents/openai.yaml` file in each folder adds a display name and default prompt for Codex.

## Skills

- [`python-package-audit`](./skills/python-package-audit/SKILL.md): Audit Python packages for correctness, API design, testing, typing, packaging, compatibility, documentation, CI, performance, and release readiness.
- [`writing-session-handoffs`](./skills/writing-session-handoffs/SKILL.md): Write a paste-ready handoff prompt that brings a fresh agent session up to speed, carrying only what it cannot load on its own or would get wrong.
- [`mutation-testing`](./skills/mutation-testing/SKILL.md): Check whether a test suite would catch real bugs by running it against small deliberate faults, including a blind round written by a subagent that never sees the tests, and add tests only for real gaps.
- [`tdd-with-mutation-testing`](./skills/tdd-with-mutation-testing/SKILL.md): Build a feature or bug fix test first, check the result against real data, and finish with a mutation round that proves the tests would catch real bugs.
- [`characterization-testing`](./skills/characterization-testing/SKILL.md): Put untested existing code under test before changing it: find a seam, control time, randomness and I/O, pin what the code does now, triage every surprising result as a bug, a contract or undecided, and show exactly which behaviors the change moved.
- [`engineering-principles`](./skills/engineering-principles/SKILL.md): General principles for writing and changing code in any project, grouped by when they apply: design, changing code, debugging and performance, security, verification, and improving how you work. Routes to `library-principles` when the project is a package.
- [`library-principles`](./skills/library-principles/SKILL.md): Add-on to `engineering-principles` for packages and libraries: the public API as a contract, versioning and deprecation, dependency ranges, and checking the published artifact, with specifics for Python and JavaScript/TypeScript.
- [`design-md`](./skills/design-md/SKILL.md): Build a project's DESIGN.md by interviewing the owner instead of inventing it: their own references and words first, then real human-made sites to react to, forced choices, and a rendered palette and type specimen with contrast checks. Writes only what the owner chose and marks the rest `TODO(owner)`. Works best alongside `anti-slop` and `frontend-design`, whose rules it cites.

## Other Useful Skills

A curated list of skills I've found useful, interesting, or worth keeping around.

### Writing

- [`unslop`](https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md): Part of [`pstack`](https://github.com/cursor/plugins/tree/main/pstack). Edit text to remove AI patterns.
- [`antislop-copywriting`](https://github.com/miqdadbadjuber/anti-slop/blob/main/skills/antislop-copywriting/SKILL.md): Part of [`anti-slop`](https://github.com/miqdadbadjuber/anti-slop) and must be used with [`antislop`](https://github.com/miqdadbadjuber/anti-slop/blob/main/antislop.md) base skill. Use when writing or editing prose: headlines, tone, CTAs, and anti-AI-writing patterns.
- [`content-and-copy`](https://github.com/rampstackco/claude-skills/blob/main/dist/pi/.agents/skills/content-and-copy/SKILL.md) and [`brand-voice`](https://github.com/rampstackco/claude-skills/blob/main/dist/pi/.agents/skills/brand-voice/SKILL.md): Write or edit website copy, blog content, and editorial pieces with attention to voice, structure, and goal. Use a voice definition created with `brand-voice` or if you already have copy samples with the voice you want to maintain, use [`ECC's brand-voice`](https://github.com/affaan-m/ECC/blob/main/skills/brand-voice/SKILL.md) instead.
- [`writing-style-and-tone`](https://github.com/social-media-skills/skills/blob/main/skills/writing-style-and-tone/SKILL.md) from [`social-media-skills`](https://github.com/social-media-skills/skills)
- [`sentry-blog-writing-guide`](https://github.com/sickn33/agentic-awesome-skills/blob/main/skills/blog-writing-guide/SKILL.md): Every Sentry blog post should be something a senior engineer would share in their team's Slack, or reference in a technical decision. Its target voice is essentially a technically strong developer explaining something to another developer, with permission for irreverence and restrained humor. It explicitly supports engineering deep-dives, product announcements, and technical storytelling.
- [`devlog`](https://github.com/lordshashank/devlog): DevLog reads your coding session transcripts, selects sessions relevant to a topic, and produces a developer blog post about the human-agent collaboration. It can also publish the blog directly to online platforms like Hashnode.
- [`technical-writing`](https://github.com/proffesor-for-testing/agentic-qe/blob/main/assets/skills/technical-writing/SKILL.md): Write clear, engaging technical content from real experience. Use when writing blog posts, documentation, tutorials, or technical articles.
- [`technical-writing (pstack)`](https://github.com/cursor/plugins/blob/main/pstack/skills/technical-writing/SKILL.md): Part of [`pstack`](https://github.com/cursor/plugins/tree/main/pstack). A layered standard for technical documents: Diátaxis to pick the document type (tutorial, how-to, reference, explanation), Google developer style for sentences, STE rules for instructions, and Global English to remove ambiguity. Use for docs, READMEs, RFCs, PR descriptions, and commit messages. Applies `unslop` to everything it writes.

### Documentation

- [`antislop-code`](https://github.com/miqdadbadjuber/anti-slop/blob/main/skills/antislop-code/SKILL.md): Part of [`anti-slop`](https://github.com/miqdadbadjuber/anti-slop) and must be used with [`antislop`](https://github.com/miqdadbadjuber/anti-slop/blob/main/antislop.md) base skill. Remove generic AI-slop comments from code.

### Design & UI

- [`anti-slop`](https://github.com/miqdadbadjuber/anti-slop): A collection of skills for reducing generic AI-generated UI, copy, accessibility issues, responsive-layout problems, and low-value code comments. Works as a filter of what not to do.
- [`frontend-design`](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md): Anthropic's skill for creating distinctive frontend visual direction grounded in the product, audience, and content.
- [`ui-ux-pro-max`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill): Design intelligence toolkit with style, palette, typography, UX, layout, and framework guidance for web and mobile. Extensive breadth of styles, fonts, patterns, tech stacks, etc.

### Code Quality & Tooling

- [`anti-slop (TS/JS)`](https://github.com/dmmulroy/anti-slop): Opinionated Oxlint rules and an installation skill for catching low-evidence TypeScript and JavaScript patterns, particularly unsafe type assertions, unnecessary widening, and weak boundary handling.
- [`typescript-best-practices`](https://github.com/cursor/plugins/blob/main/pstack/skills/typescript-best-practices/SKILL.md): Part of [`pstack`](https://github.com/cursor/plugins/tree/main/pstack). One table of TypeScript rules: discriminated unions, branded types, no `as` casts, `unknown` over `any`, schema-derived types, exhaustiveness checks, and validation at boundaries. Remove `disable-model-invocation: true` from its frontmatter so it applies automatically to `.ts` and `.tsx` files.
- [`blast-radius`](https://github.com/cursor/plugins/blob/main/pstack/skills/blast-radius/SKILL.md): Part of [`pstack`](https://github.com/cursor/plugins/tree/main/pstack). Find what a change could break outside its diff: it finds the one fact the change is safe because of and proves it with a script against the real code instead of a convincing writeup. Writes its report through `unslop`.

### Testing & Verification

- [`principle-test-behavior-not-implementation`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-test-behavior-not-implementation/SKILL.md): Part of [`pstack`](https://github.com/cursor/plugins/tree/main/pstack). Keep a test only if it would fail when every imported function returned `undefined`, and fix or delete the five kinds of test that can't fail for a real defect. Remove `disable-model-invocation: true` from its frontmatter so it applies automatically whenever a test is written or changed.
- [`create-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md) and [`maintain-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/maintain-verification-skill/SKILL.md): Part of [`pstack`](https://github.com/cursor/plugins/tree/main/pstack). Generate a project-local skill that launches the app, drives it the way a user does, and captures evidence, with a feature map that the maintain skill keeps in sync as the app changes. Both write to and look in `.cursor/skills/verify-<app>/`; outside Cursor, change that path to your agent's skills directory (for example `.claude/skills/`).

### Content & Media

- [`brag`](https://github.com/latent-spaces/brag): Turn a project into a short, polished launch video with project-specific storytelling, motion, music, and share copy.

### Startup & Product

- [`founder`](https://github.com/emotixco/claude-skills-founder): Claude Code plugin with 13 skills for startup founders: idea validation, product brief, competitor matrix, personas, customer interview scripts (The Mom Test), MVP scope, pricing, go-to-market, landing page copy, onboarding emails, pitch deck outline, fundraise prep, and stage metrics. Skills share a `founder/` folder, so each one reuses what earlier ones found. Facts about the outside world come with source links or are marked as estimates, and your own metrics, customers and quotes are never invented. Install it as a whole plugin: every skill reads a shared conventions file through the plugin's path.

## Workflows

How the skills above combine. Each workflow lists its skills in the order they come into play.

### Default stack for any project

The loop every code change goes through.

- **Always on:** `engineering-principles`, plus `library-principles` when the project is a package, and `writing-session-handoffs` when work spans sessions.
- **Behavior changes:** `tdd-with-mutation-testing`, with the mutation round sized to the change.
- **Changing untested code:** `characterization-testing` first, to pin what the code does now.
- **TypeScript and JavaScript:** `typescript-best-practices` and `anti-slop (TS/JS)`.
- **Before merging a risky change:** `blast-radius`.
- **Comments, PR descriptions and commit messages:** `antislop-code`, `technical-writing (pstack)` and `unslop`.

Not covered yet: understanding unfamiliar code before changing it. pstack's `how` and `why` do this, but need adapting outside Cursor.

### Tests on existing code

1. `characterization-testing` for code with no tests: pin its current behavior.
2. `principle-test-behavior-not-implementation` for existing tests: drop or fix the ones that can never fail.
3. `mutation-testing` to measure what the tests actually catch.
4. Close the gaps it finds, following its triage.

### Web or app feature

1. `design-md` once per project, before any UI work: interview the owner for the visual direction and write it to DESIGN.md. Run it again when the direction changes.
2. `frontend-design` or `ui-ux-pro-max` to build the UI from DESIGN.md, with `anti-slop` as a filter for what not to do.
3. The default stack for the logic.
4. `create-verification-skill` once per project. After that, run the generated `verify-<app>` skill after each change, and `maintain-verification-skill` periodically.

Outside Cursor, change the `.cursor/skills/` path in both verification skills first.

### Long or multi-session work

1. Plan with the "Order the work" section of `engineering-principles`, or your agent's plan mode: small units that each end in a state you can verify.
2. Build each unit with the default stack.
3. `writing-session-handoffs` between sessions.
4. `devlog` at the end, if you want to write it up.

### Writing and publishing

- **Project docs** (READMEs, how-tos, reference, explanation): `technical-writing (pstack)`.
- **Blog posts:** `sentry-blog-writing-guide` or `technical-writing`. To start from your coding sessions, draft with `devlog`, then rewrite it with the Sentry guide: tell it to narrate as you instead of the agent, and to ignore the Sentry branding.
- **Website copy:** `content-and-copy` with `brand-voice`.
- **Final pass on any prose:** `unslop` or `antislop-copywriting`.
- **Launch:** `brag`.

## License

[MIT](./LICENSE). `engineering-principles` adapts principles from pstack, also MIT; see [THIRD_PARTY_NOTICES.md](./THIRD_PARTY_NOTICES.md).
