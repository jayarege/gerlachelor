---
name: Jack's Bachelor Party
mode: operate
platform: web
reference: the page's own link-preview poster (preview.jpg) — 1920s Art Deco travel posters, black and gold, sunburst and stepped corners — plus an NFL depth chart for the roster
colors:
  canvas: "#0D0F13"      # near-black with a blue cast, like the poster sky
  surface: "#15181E"     # roster slots and April panels
  ink: "#F1E9D8"         # warm ivory, never pure white
  ink-muted: "#A9A08C"   # tinted from the gold, not flat gray
  line: "#2E2B24"        # hairlines; gold at low strength
  accent: "#D4AF5A"      # gold: poster art, section rules, the "most open" marker. Nothing else.
  signal:
    open:  { bg: "#173A23", ink: "#A9E6BC", solid: "#3FB56C" }
    soft:  { bg: "#43380F", ink: "#F0D58A", solid: "#D9B23E" }   # also festival weekends
    firm:  { bg: "#4E1D1A", ink: "#F2B3AC", solid: "#E05B4E" }
    none:  { solid: "#3A3C42" }
typography:
  display: { family: "Limelight", weight: 400, size: "26 to 40px", line: 1.05, tracking: 0.01em }   # section heads, weekend dates, poster title
  poster:  { family: "Poiret One", use: "poster only (thin; never below 20px)" }
  body:    { family: "Hanken Grotesk", weight: 400, size: 16px, line: 1.5 }
  label:   { family: "Hanken Grotesk", weight: 600, size: "12 to 14px" }
radius: { sm: 2px, md: 3px, lg: 6px }   # status squares / slots, tags / notice
spacing: [2, 4, 8, 12, 16, 24, 32, 48, 72]
shadow: none
motion: none
dials: { variance: 3, motion: 1, density: 6 }
---

## Identity

A team sheet for the trip, dressed like the poster the guys see in the text thread. The poster carries all the drama. Everything under it is a clean sheet: who is starting, who is questionable, who has not checked in, and how each April weekend looks.

Dark only, on purpose: the poster is black and gold and the page continues it.

## Layout

```
[ deco poster: JACK'S / BACHELOR PARTY / CABO SAN LUCAS, El Arco, sunburst ]
Updated Dec 15, 12:31 PM          legend: Open  Soft no / festival  Firm no  No answer

DEPTH CHART ─────────────────────────────────────────────
Starters      1 Chad ▪▪▪▪   2 Kyle ▪▪▪▪   3 Tiegen ▪▪▪▪ ...
11            (slots wrap, 4 squares = the 4 April weekends)
─────────────────────────────────────────────────────────
No word yet   1 Patrick ▪▪▪▪  ...
4

APRIL ───────────────────────────────────────────────────
Apr 3-4        Apr 10-11       Apr 17-18       Apr 24-25
11 of 15 in    Coachella       11 of 15 in     Stagecoach
▮▮▮▮▮▮▮▮▮▮▮▯▯▯▯ All 15 marked  ...             All 15 marked
Open 11 ...
```

Below 900px: depth chart label sits above its slots (two slots per row on phones); April weekends stack.

## Do

- Depth chart groups, in order: Starters (Open for every April weekend that is not a festival), Questionable (answered, but not Open for all of them), No word yet (no April answer). Empty groups are hidden.
- Slot numbers are depth order within the group (sheet order), the one place numbering is honest.
- Festival weekends where everyone has the same label collapse to one line instead of repeating 15 names.
- Gold appears only in the poster, the section rules, and "Most open".

## Don't

- No cards with shadows, no gradients outside the poster, no animation, no icons or emoji.
- No light theme; no third color family beyond the status colors.

## Voice

Football sheet terms, plain words: Starters, Questionable, No word yet, "11 of 15 in".
