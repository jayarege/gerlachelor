---
name: Bachelor party weekends
mode: operate
platform: web
reference: the "April and May 2027 Weekends" sheet this page mirrors (green Open, yellow Soft no, red Firm no, yellow festival labels)
colors:
  light: { canvas: "#F2F4F5", surface: "#FFFFFF", ink: "#14212B", ink-muted: "#566772", line: "#D5DDE2", accent: "#1B5FA6" }
  dark:  { canvas: "#0F151B", surface: "#161F27", ink: "#E7EDF0", ink-muted: "#94A4AE", line: "#27333D", accent: "#7CB8EE" }
  signal:
    open: { light: "#D5EFDB / #0E5527", dark: "#164428 / #9FE4B3", solid: "#2E9A57 / #3FB56C" }
    soft: { light: "#FAE9AE / #684B00", dark: "#473907 / #F1D573", solid: "#DDAE17 / #E3BC3A" }   # also every festival or other label
    firm: { light: "#F7D2CE / #85190F", dark: "#571C19 / #F4B4AE", solid: "#D4483B / #E05B4E" }
typography:
  display: { family: "Bricolage Grotesque", weight: 700, size: "30 to 46px", line: 1.04, tracking: -0.02em }   # title, weekend dates, tallies
  body:    { family: "Hanken Grotesk", weight: 400, size: 16px, line: 1.5 }
  label:   { family: "Hanken Grotesk", weight: 600, size: "13 to 14px" }
radius: { sm: 2px, md: 3px, lg: 6px }   # swatches / cells and tags / the notice box
spacing: [2, 4, 8, 12, 16, 20, 28, 48]
motion: none
dials: { variance: 3, motion: 1, density: 6 }
---

## Identity

A roll call the guys open from a text. It answers two questions fast: which weekend has the most people in, and who still has not answered. It follows the phone's light or dark setting, because that is where it gets read.

## Do

- Keep the sheet's meaning for color: green is in, red is out, yellow is a soft no or a festival weekend. Color is never the only signal: every answer also has its word or sits under a labeled group.
- Phones and tablets get one weekend per row with names grouped by answer. Screens 1000px and wider get the full grid: people down the side, weekends across the top.
- Accent blue appears in one place only: the weekend, or weekends, with the most Open answers.
- Numbers are tabular. Dates use a plain hyphen ("Apr 3-4").

## Don't

- No cards, shadows, gradients, or animation. Rows are separated by hairlines.
- No third typeface, no second accent color.
- No icons or emoji.

## Components

- Weekend row (list): date, weekday line with an optional festival tag, tally at right, a 15-segment strip (one segment per person), optional note, then answer groups.
- Grid (wide): fixed layout table, 36px cells, 3px radius, unanswered cells are empty outlined slots.
- Notice: one bordered box under the legend for file problems. Hidden when there is nothing to say.
- States: placeholder bars while loading, a plain message if the answers cannot be loaded, last good version kept if a newer file is broken.

## Voice

Plain and short. "Open", "Soft no", "Firm no", "No answer". Says what happened and what to do next ("Check your connection, then reload the page.").
