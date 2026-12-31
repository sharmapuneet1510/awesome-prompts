---
name: Layered Glass UI Skill
version: 1.0
description: >
  Visual rules for any UI surface — one primary element per screen, an 8-point
  spacing grid, four font sizes, four distinct glass layers, and one light
  direction — plus ten named micro-interactions, a motion budget, and an
  accessibility floor measured on the brightest point behind the glass.
applies_to: [ui, css, react, design-system, accessibility]
tags: [ui, visual-hierarchy, spacing, typography, glass, motion, accessibility]
---

# Layered Glass UI Skill — v1.0

## Quick Card

> Read this card first. Load a section below only when the task needs it.

| | |
|---|---|
| **Use when** | Designing, building, or restyling any UI surface — page, app screen, dashboard, component — `implementer:build`, `architect:design` |
| **Skip when** | React idioms, state, or data wiring with no visual decision — `react_advanced_skill`, `frontend_skill` |
| **Inputs** | The one job of the screen, existing design tokens or brand colours, target widths, reduced-motion and contrast requirements |
| **Produces** | A `:root` token block, layout snapped to the 8-point grid, glass levels 1–3, 2–4 named interactions, a filled §11 checklist |
| **Steps** | 1. Name the one thing (§1) → 2. Lay it out in greyscale (§2) → 3. Snap to the grid and the four sizes (§3, §4) → 4. Light, then glass, then accent (§5, §6, §7) → 5. Add 2–4 named interactions (§8) → 6. Accessibility pass (§9) → 7. Checklist (§11) |
| **Done when** | §11 passes against the rendered screen at 375px and 1440px, and every rule broken on purpose is named to the user |
| **Senior defaults** | One filled accent button per view · spacing is a multiple of 8, with 4 only inside a component · four font sizes — vary weight, not size · never stack more than two blurred panes, never blur a long list · one light direction for every highlight, border, and shadow · animate `transform` and `opacity` only · contrast measured on the brightest point behind the glass · a solid fallback for no-blur and `prefers-reduced-transparency` |
| **Load on demand** | §1 order of work · §2 hierarchy · §3 grid · §4 type · §5 glass · §6 light · §7 tokens · §8 interactions · §9 accessibility · §10 anti-patterns · §11 checklist |
| **Run report** | `html_report_skill` — adds: Rules applied · Rules broken on purpose · Contrast measurements · Checklist result |
| **Pairs with** | `frontend_skill`, `react_advanced_skill`, `html_report_skill` |

Five rules, then ten named interactions. Fix the static design first and add
motion last: motion cannot rescue a weak layout. If the project already has a
design system or brand colours, keep them and apply these rules through its
tokens — this skill owns the rules, not the palette.

---

## 1. Order of Work

1. Write down the one thing the user must see or do on this screen.
2. Lay it out in greyscale, using only size, weight, and spacing.
3. Snap everything to the 8-point grid and the four font sizes.
4. Add ambient light, then glass layers, then the accent colour.
5. Add only the interactions that explain a change of state.
6. Run the §11 checklist against the rendered screen.

Doing this in another order produces the classic failure: a decorated layout
that still has no focal point.

---

## 2. Rule 1 — Visual Hierarchy

- Each screen has **one** primary element, up to three secondary ones, and everything else is quiet.
- Build emphasis in this order: position, size, weight, contrast, then colour. Colour is the last resort, not the first.
- One filled accent button per view. Other actions are outlined or plain text.
- Three text strengths only: strong, muted, faint. Faint is decoration — never put needed information there.
- Space inside a group is smaller than space between groups (for example 8 inside, 32 between). Grouping by proximity beats grouping by border.
- **Squint test:** blur the screen. The primary element must still stand out first.

---

## 3. Rule 2 — The 8-Point Grid

- Spacing and sizes use multiples of 8: 8, 16, 24, 32, 48, 64, 96.
- 4 is allowed only for small gaps inside a component, such as icon to label.
- Hairline borders (1px) are exempt.
- Controls are 48 high by default, 40 when compact. Touch targets are at least 48 × 48.
- Nested corners: inner radius = outer radius − padding. A 24 card with 8 padding gives 16 inside.

---

## 4. Rule 3 — Four Font Sizes, Not Ten

| Token | Size / line height | Use |
|---|---|---|
| `--fs-display` | 40 / 48 | One headline or key number per view |
| `--fs-title` | 24 / 32 | Section and card titles |
| `--fs-body` | 16 / 24 | Text, inputs, buttons |
| `--fs-small` | 14 / 20 | Labels, captions, metadata |

- Need more variation? Change weight (400 or 600) or text strength — not size.
- One font family, two at most. Use tabular numbers for data.
- On phones the display size may drop to 32 / 40. It is still one of the four.

---

## 5. Rule 4 — Layered Glass

Glass shows depth, so each level must look different:

| Level | Use | Blur | Fill |
|---|---|---|---|
| 0 | Page background with ambient light | none | solid |
| 1 | Cards, panels | 16px | 6% white |
| 2 | Sticky bars, menus | 24px | 10% white |
| 3 | Dialogs | 32px | 14% white, over a dimmed page |

- Every pane gets a 1px light border, a brighter top edge, and a soft shadow.
- Glass needs something behind it. On a flat background, use a solid surface instead.
- Never stack more than two blurred panes, and never blur long lists or many items — it is slow on phones.
- Long text and data tables sit on a more solid fill.
- Give a solid fallback where blur is unsupported or the user asks for reduced transparency (§7).

---

## 6. Rule 5 — Ambient Light

- Choose **one** light direction, normally top left. Highlights, borders, and shadows all follow it.
- Use two or three large, soft colour glows behind the content, at 15–30% strength, from neighbouring hues.
- Put the strongest glow behind the primary element, so the light supports the hierarchy of §2.
- Tint shadows with the background hue instead of pure black.
- Keep it still, or drift it very slowly (20 seconds or more). It must never compete with content.

---

## 7. Starter Tokens

Dark theme. Change the accent to suit the brand; keep the scale.

```css
:root {
  --s1: 8px; --s2: 16px; --s3: 24px; --s4: 32px; --s6: 48px; --s8: 64px;
  --font: Inter, system-ui, sans-serif;
  --fs-display: 600 40px/48px var(--font);
  --fs-title: 600 24px/32px var(--font);
  --fs-body: 400 16px/24px var(--font);
  --fs-small: 400 14px/20px var(--font);
  --bg: #0b0e14; --surface: #171b24;
  --text: #f4f6fa; --muted: #a9b1c0;
  --accent: #e8a94a; --on-accent: #1a1206;
  --edge: rgb(255 255 255 / .12); --edge-top: rgb(255 255 255 / .28);
  --fast: 160ms; --base: 240ms; --slow: 400ms;
  --ease-out: cubic-bezier(.2, .8, .2, 1);
  --spring: cubic-bezier(.34, 1.56, .64, 1);
}
body {
  margin: 0; color: var(--text); font: var(--fs-body);
  background:
    radial-gradient(60vw 60vw at 15% 0%, rgb(232 169 74 / .22), transparent 70%),
    radial-gradient(50vw 50vw at 90% 30%, rgb(196 96 72 / .16), transparent 70%),
    var(--bg);
}
.glass {
  background: var(--surface);
  border: 1px solid var(--edge); border-top-color: var(--edge-top);
  border-radius: 24px; padding: var(--s3);
  box-shadow: 0 16px 48px rgb(4 6 12 / .45);
}
@supports ((backdrop-filter: blur(1px)) or (-webkit-backdrop-filter: blur(1px))) {
  .glass   { background: rgb(255 255 255 / .06); -webkit-backdrop-filter: blur(16px) saturate(140%); backdrop-filter: blur(16px) saturate(140%); }
  .glass-2 { background: rgb(255 255 255 / .10); -webkit-backdrop-filter: blur(24px) saturate(140%); backdrop-filter: blur(24px) saturate(140%); }
  .glass-3 { background: rgb(255 255 255 / .14); -webkit-backdrop-filter: blur(32px) saturate(140%); backdrop-filter: blur(32px) saturate(140%); }
}
@media (prefers-reduced-transparency: reduce) {
  .glass, .glass-2, .glass-3 { background: var(--surface); -webkit-backdrop-filter: none; backdrop-filter: none; }
}
:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important; transition-duration: .01ms !important; }
}
```

Use `.glass` alone for level 1, and add `.glass-2` or `.glass-3` to it for the
higher levels. The solid `.glass` declaration comes first on purpose: it is the
fallback wherever `backdrop-filter` is unsupported or switched off.

For a light theme, override the same tokens — pale background, white glass at
50–70%, dark text, lighter shadows:

```css
:root.light {
  --bg: #eef1f7; --surface: #ffffff;
  --text: #11141c; --muted: #525a6b;
  --edge: rgb(16 20 30 / .10); --edge-top: rgb(255 255 255 / .70);
}
:root.light .glass { box-shadow: 0 12px 32px rgb(16 20 30 / .12); }
@supports ((backdrop-filter: blur(1px)) or (-webkit-backdrop-filter: blur(1px))) {
  :root.light .glass   { background: rgb(255 255 255 / .55); }
  :root.light .glass-2 { background: rgb(255 255 255 / .65); }
  :root.light .glass-3 { background: rgb(255 255 255 / .75); }
}
```

---

## 8. Named Interactions

The user can ask for these by name. Pick the two to four that fit the screen.
Do not add all ten unless asked.

| # | Name | Behaviour |
|---|---|---|
| 1 | **Search Expand** | A search icon widens into a full field and takes focus. Escape, or leaving it empty, closes it. 240ms |
| 2 | **Skeleton Handoff** | Placeholders match the real layout exactly, then cross-fade to content in 240ms with no jump. Skip them if loading takes under about 300ms |
| 3 | **Tab Pill Glide** | One shared pill slides and resizes to the selected tab, instead of each tab switching its own background. 240ms |
| 4 | **Toggle Squash** | The knob stretches slightly in its direction of travel, then settles round. 240ms on the spring curve |
| 5 | **Origin-Aware Menu** | A menu grows from the button that opened it (`transform-origin` on that corner), from 95% scale and transparent. Opens in 160ms, closes faster |
| 6 | **Magnetic Button** | The main button leans up to 8px towards a nearby pointer and springs back. Mouse only, and only on one key button |
| 7 | **Button to Progress** | The pressed button becomes its own progress indicator, then shows success or error. Keep its footprint reserved, block double submits, and show real progress or an honest spinner |
| 8 | **Velocity Tilt** | A dragged card tilts with the speed of the drag, up to 8 degrees, and settles on release. Smooth the speed so it does not jitter |
| 9 | **Hold to Confirm** | A destructive action fills over about one second while held, and cancels on release. It must work with a held Space or Enter, and offer a normal confirm dialog as an alternative |
| 10 | **Liquid Heart** | On like, the heart fills from the bottom with a small wave, then a slight pop. Update the state at once, and undo it if saving fails |

### Motion rules

- Animate only `transform` and `opacity` where possible.
- Feedback on press starts within 100ms. Most motion lasts 160–240ms, and never more than 400ms, apart from holds and real progress.
- Animations can be interrupted and reversed. They never block input.
- With reduced motion on, show the end state straight away, and turn off magnetic, tilt, and wave effects in JavaScript too — the CSS override in §7 does not stop a script.

---

## 9. Accessibility, Always

- Text contrast is at least 4.5:1, or 3:1 for large text, icons, and control edges. Measure it on glass at the **brightest** point behind the pane, not the average.
- Everything works by keyboard, with visible focus. Use real `button`, `input`, and `label` elements.
- Never use colour alone to show a state.
- Announce loading and results to screen readers with a polite live region.
- Honour `prefers-reduced-motion` and `prefers-reduced-transparency`; neither may remove information.

---

## 10. Anti-Patterns

| Symptom | Cause | Fix |
|---|---|---|
| Nothing stands out; the screen reads as one grey mass | Every element at the same size and weight, hierarchy attempted with colour | §2 — set one primary element, rebuild emphasis from position and size |
| Three filled buttons competing in one view | Emphasis applied per component instead of per screen | One filled accent button; outline or text for the rest |
| Spacing looks almost right but never settles | Ad-hoc values (13, 18, 22) and no inside/between distinction | §3 — snap to multiples of 8; inside a group < between groups |
| Ten type sizes creep in over a sprint | New size added for every new need | §4 — four sizes; vary weight or text strength instead |
| Glass panes look flat and identical | One blur and fill reused at every depth | §5 — levels 1/2/3 differ in both blur and fill |
| Phone scrolling stutters | Blur on a long list, or blurred panes stacked | Blur at most two panes; list rows sit on a solid fill |
| Text on glass is unreadable over one corner of the background | Contrast checked against the average backdrop | §9 — measure on the brightest point; raise the fill or solidify the pane |
| Lighting looks incoherent | Shadows fall one way, highlights another | §6 — one light direction for every highlight, border, and shadow |
| Motion feels sticky or blocks typing | Animating layout properties, or waiting for an animation to finish | §8 — `transform` and `opacity` only; keep motion interruptible |
| Reduced motion still animates | Only the CSS override added | Gate the JavaScript effects on the same media query |

---

## 11. Checklist

Look at the rendered screen at 375px and 1440px wide before delivering, then confirm:

✅ One clear primary element passes the squint test
✅ All spacing is a multiple of 8 (4 only inside components)
✅ Four font sizes or fewer
✅ Glass levels are distinct, with no more than two stacked
✅ One light direction throughout
✅ Contrast measured on the brightest backdrop point and passing 4.5:1 / 3:1
✅ Keyboard navigation works with visible focus
✅ Reduced motion and reduced transparency both honoured, in CSS and in JavaScript
✅ Loading, empty, error, hover, focus, and disabled states all exist
✅ Nothing overflows or scrolls sideways

Fix any failure before showing the result, and tell the user about any rule
broken on purpose.

---
> Adapted from the `layered-glass-ui` Claude Code skill — restructured for this
> repo's skill format (Quick Card, numbered sections, anti-patterns, checklist).
> See `docs/reference/credits.md`.
