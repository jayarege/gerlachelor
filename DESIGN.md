---
name: Jack's Bachelor Party
mode: operate
platform: web
reference: the header poster (poster.jpg): flat, minimalist Cabo scene. A cold beer with a lime and a golf flag on a mown green over the Pacific, sun setting by El Arco. Roster laid out like an NFL depth chart.
colors:
  canvas: "#0F1E28"      # deep Pacific navy
  surface: "#172B39"     # roster slots
  ink: "#F2EBDD"
  ink-muted: "#A6B2B7"
  line: "#24394A"
  sand: "#EFE0C4"        # poster sky; section headings
  sun: "#E8733A"         # poster flag and sun; the "Most open" tag only
  art: { sea: "#1D4B5B", green: "#3F6B3A / #4A7A43 stripes", rock: "#8A5236 / #6A3B26", bottle: "#B7782A", type: "#13293A" }
  signal:
    open:  { bg: "#173A23", ink: "#A9E6BC", solid: "#3FB56C" }
    soft:  { bg: "#43380F", ink: "#F0D58A", solid: "#D9B23E" }   # also festival weekends
    firm:  { bg: "#4E1D1A", ink: "#F2B3AC", solid: "#E05B4E" }
    none:  { solid: "#3A4C58" }
typography:
  display: { family: "Big Shoulders Display", weight: 800, size: "27 to 38px", case: upper, tracking: 0.02em }   # poster, section heads, weekend dates, tallies
  body:    { family: "Hanken Grotesk", weight: 400, size: 16px, line: 1.5 }
  label:   { family: "Hanken Grotesk", weight: 600, size: "12 to 14px" }
radius: { sm: 2px, md: 3px, lg: 6px }
spacing: [2, 4, 8, 12, 16, 24, 32, 48, 72]
shadow: none
motion: none
dials: { variance: 3, motion: 1, density: 6 }
---

## Identity

A team sheet for the trip, under the same poster the guys see in the text thread: golf, beers, Cabo. Flat shapes, few colors, bold condensed type. The poster carries the personality. Everything under it is a clean sheet: who is starting, who is questionable, who has not checked in, and how each April weekend looks.

Dark only, on purpose: the page is the ocean under the poster's sky.

## Layout

```
[ poster: JACK'S / BACHELOR PARTY / CABO SAN LUCAS, beer, flag, sunset, El Arco ]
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
- Sunset orange appears only in the poster and the "Most open" tag.

## Don't

- No cards with shadows, no gradients outside the poster, no animation, no icons or emoji.
- No light theme, no gradients, no brand names on the bottle.

## Voice

Football sheet terms, plain words: Starters, Questionable, No word yet, "11 of 15 in".
