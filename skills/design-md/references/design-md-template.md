# DESIGN.md template

The output follows Google's DESIGN.md format (version `alpha`, https://github.com/google-labs-code/design.md). YAML front matter holds the tokens, and `##` sections hold the reasoning.

- Known sections go in this order: Overview, Colors, Typography, Layout, Elevation & Depth, Shapes, Components, Do's and Don'ts. Extra sections (References, Decision log, Open questions) go after them. Duplicate headings make the file invalid.
- Leave out any section the owner didn't decide, and name it in `omitted`.
- `colors` take any CSS color. `typography` entries take `fontFamily`, `fontSize`, `fontWeight`, `lineHeight` and `letterSpacing`. `rounded` and `spacing` take dimensions such as `4px` or `1rem`. `components` take `backgroundColor`, `textColor`, `typography`, `rounded`, `padding`, `size`, `height` and `width`, and can point at tokens, as in `{colors.accent}`. A state such as hover is its own entry (`button-primary-hover`).
- Only tokens the owner chose or handed to you. Mark handed-over values as delegated in the decision log.
- antislop reads identity, personality, palette, typography, mood and the `Dial:` line. Keep the `Dial:` line exactly in this shape.

```markdown
---
version: alpha
name: <Project name>
description: <one line, in the owner's words>
colors:
  background: "#xxxxxx"
  surface: "#xxxxxx"
  text: "#xxxxxx"
  text-muted: "#xxxxxx"
  accent: "#xxxxxx"
typography:
  display:
    fontFamily: <Family>
    fontSize: <size>
    fontWeight: <weight>
    lineHeight: <ratio>
  body:
    fontFamily: <Family>
    fontSize: <size>
    lineHeight: <ratio>
rounded:
  sm: <dimension>
  md: <dimension>
spacing:
  sm: <dimension>
  md: <dimension>
  lg: <dimension>
omitted: []
---

## Overview

<What it is, who uses it and for what, from round 1.>

- Personality: <the owner's three words>
- Mood: <in the owner's words>
- Used: <where and how, from round 1>
- Signature: <the one thing people should remember>
- Dial: ENERGY <1-3> / RHYTHM <1-3> / MOTION <1-3>

## Colors

<The role of each color, where it came from, and the checked contrast pairs with their ratios.>

## Typography

<Families and roles, the scale, why these, and the content they were tested with.>

## Layout

<Density, grid, alignment, how sections vary (RHYTHM), how it reflows on a phone.>

## Elevation & Depth

<Flat or layered, and what may carry a shadow and why.>

## Shapes

<Corner radii and where each one is used.>

## Components

<Only the components the owner discussed.>

## Do's and Don'ts

- Do: <...>
- Don't: <anti-references, in the owner's words>

## References

- Liked: [<Name>](<url>): <which part, in the owner's words>
- Disliked: [<Name>](<url>): <why>
- Beyond screens: <objects, posters, games, places, eras from round 2>

## Decision log

| Decision | Source |
|---|---|
| <token or rule> | <owner said "...", picked option B, or delegated> |

## Open questions

- TODO(owner): <anything not decided yet>
```
