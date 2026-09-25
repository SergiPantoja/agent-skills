# Agent Skills

Personal collection of reusable Agent Skills and tools for software engineering workflows.

## Skills

- [`python-package-audit`](./skills/python-package-audit/SKILL.md): Audit Python packages for correctness, API design, testing, typing, packaging, compatibility, documentation, CI, performance, and release readiness.
- [`writing-session-handoffs`](./skills/writing-session-handoffs/SKILL.md): Write a paste-ready handoff prompt that brings a fresh agent session up to speed, carrying only what it cannot load on its own or would get wrong.
- [`mutation-testing`](./skills/mutation-testing/SKILL.md): Check whether a test suite would catch real bugs by running it against small deliberate faults, including a blind round written by a subagent that never sees the tests, and add tests only for real gaps.
- [`tdd-with-mutation-testing`](./skills/tdd-with-mutation-testing/SKILL.md): Build a feature or bug fix test first, check the result against real data, and finish with a mutation round that proves the tests would catch real bugs.

## Other Useful Skills

A curated list of skills I've found useful, interesting, or worth keeping around.

### Writing

- [`unslop`](https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md): Edit text to remove AI patterns.
- [`antislop-copywriting`](https://github.com/miqdadbadjuber/anti-slop/blob/main/skills/antislop-copywriting/SKILL.md): Part of [`anti-slop`](https://github.com/miqdadbadjuber/anti-slop) and must be used with [`antislop`](https://github.com/miqdadbadjuber/anti-slop/blob/main/antislop.md) base skill. Use when writing or editing prose: headlines, tone, CTAs, and anti-AI-writing patterns.
- [`content-and-copy`](https://github.com/rampstackco/claude-skills/blob/main/dist/pi/.agents/skills/content-and-copy/SKILL.md) and [`brand-voice`](https://github.com/rampstackco/claude-skills/blob/main/dist/pi/.agents/skills/brand-voice/SKILL.md): Write or edit website copy, blog content, and editorial pieces with attention to voice, structure, and goal. Use a voice definition created with `brand-voice` or if you already have copy samples with the voice you want to mantain, use [`ECC's brand-voice`](https://github.com/affaan-m/ECC/blob/main/skills/brand-voice/SKILL.md) instead.
- [`writing-style-and-tone`](https://github.com/social-media-skills/skills/blob/main/skills/writing-style-and-tone/SKILL.md) from [`social-media-skills`](https://github.com/social-media-skills/skills)
- [`sentry-blog-writing-guide`](https://github.com/sickn33/agentic-awesome-skills/blob/main/skills/blog-writing-guide/SKILL.md): Every Sentry blog post should be something a senior engineer would share in their team's Slack, or reference in a technical decision. Its target voice is essentially a technically strong developer explaining something to another developer, with permission for irreverence and restrained humor. It explicitly supports engineering deep-dives, product announcements, and technical storytelling.
- [`devlog`](https://github.com/lordshashank/devlog): DevLog reads your coding session transcripts, selects sessions relevant to a topic, and produces a developer blog post about the human-agent collaboration. It can also publish the blog directly to online platforms like Hashnode.
- [`technical-writing`](https://github.com/proffesor-for-testing/agentic-qe/blob/main/assets/skills/technical-writing/SKILL.md): Write clear, engaging technical content from real experience. Use when writing blog posts, documentation, tutorials, or technical articles.

### Documentation

- [`antislop-code`](https://github.com/miqdadbadjuber/anti-slop/blob/main/skills/antislop-code/SKILL.md): Part of [`anti-slop`](https://github.com/miqdadbadjuber/anti-slop) and must be used with [`antislop`](https://github.com/miqdadbadjuber/anti-slop/blob/main/antislop.md) base skill. Remove generic AI-slop comments from code.

### Design & UI

- [`anti-slop`](https://github.com/miqdadbadjuber/anti-slop): A collection of skills for reducing generic AI-generated UI, copy, accessibility issues, responsive-layout problems, and low-value code comments. Works as a filter of what not to do.
- [`frontend-design`](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md): Anthropic's skill for creating distinctive frontend visual direction grounded in the product, audience, and content.
- [`ui-ux-pro-max`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill): Design intelligence toolkit with style, palette, typography, UX, layout, and framework guidance for web and mobile. Extensive breadth of styles, fonts, patterns, tech stacks, etc.

### Code Quality & Tooling

- [`anti-slop (TS/JS)`](https://github.com/dmmulroy/anti-slop): Opinionated Oxlint rules and an installation skill for catching low-evidence TypeScript and JavaScript patterns, particularly unsafe type assertions, unnecessary widening, and weak boundary handling.

### Content & Media

- [`brag`](https://github.com/latent-spaces/brag): Turn a project into a short, polished launch video with project-specific storytelling, motion, music, and share copy.
