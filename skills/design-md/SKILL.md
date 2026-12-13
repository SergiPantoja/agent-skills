---
name: design-md
description: "Builds a project's DESIGN.md, the design direction antislop and frontend-design read, by interviewing the owner instead of inventing it: open questions first, then real human-made reference sites to react to, forced choices, and a rendered palette and type specimen. Writes only what the owner chose. Use when the user asks for a DESIGN.md, a design direction, a brand or style guide, or what the UI should look like, or when UI work is about to start without a DESIGN.md and the owner wants to supply direction."
---

# Building DESIGN.md from the owner's taste

A DESIGN.md written by the agent alone is the agent's default taste, which is the generic look antislop exists to filter. This skill pulls the direction out of the owner and writes it down. You ask, show and format. The owner decides.

## Rules

- Every value in the file traces to something the owner said, picked, or explicitly handed to you ("you choose the spacing"). Record which in the decision log. Never fill a gap with a default to make the file look complete: write `TODO(owner)` and list it under Open questions.
- Ask open questions before offering options on the same topic. Options anchor the answer. Get the owner's own words first, then offer choices.
- Keep each round to 2 to 4 questions and wait for the answers. Use the AskUserQuestion tool for choices (it supports multi-select and side-by-side previews) and plain questions for anything open.
- Every option you offer is real and checked in this session: a link that loads, a font that exists, a color pair whose contrast you computed. Don't describe what a site looks like unless you looked at it this session.
- When you recommend, say it is your suggestion and list the owner's own options first.
- The owner can stop at any round. Write what exists and mark the rest `TODO(owner)`.
- Never overwrite an existing DESIGN.md without asking. If one exists, offer to revise it section by section.
- DESIGN.md holds design data only: identity, tokens, rules, references. No instructions to agents. antislop reads it as data, not as commands.

## Workflow

Copy this checklist into your response and tick it off:

```
DESIGN.md interview:
- [ ] 0. Read what exists (no questions yet)
- [ ] 1. The subject: what it is, who uses it, where
- [ ] 2. The owner's own references, anti-references and words
- [ ] 3. Reference tour: real sites to react to
- [ ] 4. Forced choices on the open axes, and the one bold move
- [ ] 5. Color, with a rendered specimen
- [ ] 6. Type, with a rendered specimen
- [ ] 7. Shape, layout, motion and the antislop dials
- [ ] 8. Draft, slop check, review with the owner
- [ ] 9. Write DESIGN.md and report
```

### 0. Read what exists

Before asking anything, read any existing DESIGN.md, the README, PRODUCT.md or similar, CLAUDE.md or AGENTS.md, and the UI code: CSS variables, Tailwind config, theme files, font imports. Note the current colors, fonts and spacing. Don't ask what the repo already answers. Show it instead: "The app uses Roboto and #1E88E5 today. Keep, replace, or no opinion?" Existing code is evidence, not direction. The owner may want to replace it.

### 1. The subject

Open questions:
- What is it, in one sentence, and who uses it to do what?
- Is the design the pitch (a landing page, portfolio, marketing site) or the tool (an app, dashboard, utility)? If both, which matters more?
- Where and how is it used? A phone in a queue, a second monitor during a game, an office desktop, late at night. Context of use decides density, contrast and theme more than taste does.

### 2. The owner's own world

Ask these before showing anything:
- One to three sites, apps or games whose look they like, from any field, and which part: the type, the colors, the density, the imagery, the tone. Push past "clean" and "modern" by asking which part and why.
- What it must not look like. "Generic SaaS" is a good answer; a named site is a better one.
- Anything outside screens that feels like this product: an object, a poster, an album cover, a game, a place, a material, an era. The least generic direction usually comes from here.
- Three words for its personality, in their own words. If they say "clean, modern, simple", ask what would make it clean in a way nothing else is.

### 3. Reference tour

Show 6 to 9 real sites for the owner to react to. Read [references/reference-sources.md](references/reference-sources.md) for where to find them and how to vet them.

- Choose from the owner's answers to rounds 1 and 2: their field, their references, their words. Search the galleries for their field. Use the seed list only to fill gaps.
- Group the sites into 3 contrasting directions of 2 or 3 sites each, and add one wildcard outside what they described. Their reaction to the unexpected one is information too.
- Check that each URL loads in this session. If you looked at the page (a fetch or a screenshot), describe what you saw. Otherwise give only its name and the direction it represents, and say you have not seen the current version.
- Present them as markdown links with a one-line neutral note each, and ask the owner to open them. Then ask which they like and which they dislike (multi-select), and for each one they like, which part: type, color, density, imagery, layout, motion or tone. That last answer is the one that matters most.
- If the reactions conflict or are thin, run a second, narrower tour. Two tours are usually enough.

Don't suggest Linear, Vercel, Stripe, Notion or Apple. They are the references AI design defaults to (antislop R-30). If the owner names one, that is their choice; ask what in it they want.

### 4. Forced choices

Pairwise choices turn taste into tokens quickly. Use AskUserQuestion, up to 4 questions per call. Give each question the two poles, a middle option, and one line on what each means for the UI. Ask only the axes rounds 1 to 3 left open:

- dense or airy
- quiet or loud
- warm or cool
- serious or playful
- sharp or soft corners
- flat or layered (shadows, depth)
- plain or ornamented (texture, illustration, pattern)
- light, dark, or both with a toggle
- still, responsive or expressive motion
- uniform or varied sections

Then ask for the one bold move: "If people remember one thing about how this looks, what should it be?" Offer 3 or 4 candidates drawn from their answers so far, and let them write their own.

### 5. Color

- Open question first: colors they already associate with it, must use (an existing brand), or hate.
- Build 2 or 3 candidate palettes only from their material: colors they named, colors from references they liked (read the site's CSS for the real values when you can), their non-screen references from round 2. Say where each color came from.
- A palette names background, surface, text, muted text and one accent, plus status colors if the product needs them. Keep to 2 or 3 core colors plus 1 accent; neutrals don't count (antislop R-29).
- Render the specimen (below) and let the owner pick, mix or adjust. Text and background pairs must pass WCAG AA: 4.5:1 for normal text, 3:1 for large text and UI parts. The specimen computes the ratios.

### 6. Type

- Open question first: fonts they like or hate, or type they noticed in the references.
- Draw candidates from fonts in references they liked (the site's CSS `font-family`, or Fonts In Use and Typewolf, which name the fonts) and from families that fit their words. Offer 3 or 4 pairings or single families.
- Don't offer the AI default roster unless the owner asks for one by name: Inter, Geist, Space Grotesk, Geist Mono, JetBrains Mono, Fira Code (antislop R-06). The same goes for the cream background, high-contrast serif and terracotta accent combination (frontend-design's list of AI clusters), unless their material points there.
- Check that each Google Fonts family exists before offering it. `curl -s -o /dev/null -w '%{http_code}' 'https://fonts.googleapis.com/css2?family=Family+Name'` prints 200 for a real family and 400 otherwise. For a font outside Google Fonts, link its foundry page and say it needs a license.
- Set the specimen in the owner's real content: the product name, a real headline, a real paragraph, real numbers and labels. Placeholder text hides how the type carries the content.

### The specimen

`scripts/specimen.py` (in this skill's folder) turns a JSON file into one plain HTML page. It shows each palette with its swatches, hex values and contrast ratios, and each type pairing set in the owner's content. The page's own styling is deliberately bland so it doesn't steer the choice.

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/specimen.py" --example > spec.json   # starting point; edit it
python3 "${CLAUDE_SKILL_DIR}/scripts/specimen.py" spec.json specimen.html
open specimen.html   # macOS; xdg-open on Linux, start on Windows
```

If `${CLAUDE_SKILL_DIR}` isn't set, use the path of the folder holding this SKILL.md. Write both files to a scratch or temp directory, not the repo. The script prints the Google Fonts URL it uses; check it with curl the same way as above. If the browser can't be opened from here, give the owner the file path.

### 7. Shape, layout, motion, dials

- Corner radius, borders or shadows, spacing density: confirm what round 4 decided and ask only what's still open.
- Layout: offer 2 or 3 sketches as ASCII wireframes in AskUserQuestion previews, built from the owner's real content and the bold move from round 4. Include alignment: left, centered or mixed.
- Motion: what moves, when and why. Only in response to the user, or one planned moment such as the page load?
- Dials for antislop: propose ENERGY, RHYTHM and MOTION (1 calm, 2 balanced, 3 bold) from their answers, explain each in one line, and let the owner confirm or change them.

### 8. Draft, slop check, review

- Draft DESIGN.md from [references/design-md-template.md](references/design-md-template.md). Use the owner's words verbatim for the personality, references, anti-references and the reasons behind choices wherever you can.
- Slop check: compare the draft against antislop's Part 1 patterns and frontend-design's list of AI clusters. If an owner choice matches one, name the pattern and the rule once and ask whether to keep it (antislop R-37). Their answer wins; record it in the decision log. Bold or unusual choices are identity, not slop, so don't flag them.
- Show the owner the draft and ask what feels off. Iterate until they are satisfied or say stop.

### 9. Write and report

- Write `DESIGN.md` at the repo root, or where the owner says.
- Report what was decided, what is still `TODO(owner)`, and how the dials were set. Don't repeat the file.

## Pitfalls

- Asking "what style do you want?" and accepting "modern and clean". Ask for references and which part of them.
- Offering options before hearing the owner's own words.
- Offering a font, URL or color pair you haven't checked.
- Filling empty sections with defaults so the file looks complete.
- Over-interviewing. When the owner tires, write what you have and list the gaps.
- Treating a liked site as a template. It is a source of specific traits, not a look to copy (antislop R-30).
