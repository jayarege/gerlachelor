# Bachelor party weekends

Jack's Bachelor Party in Cabo: a depth chart of who is in, then the April weekends. Live page: https://jayarege.github.io/bachelor-party/

The page is `index.html`. Every answer lives in `data.json`. Change `data.json` and the page follows.

## Change an answer

1. Open [`data.json`](data.json) on GitHub and tap the pencil to edit.
2. Find the weekend by its Saturday, for example `"sat": "2027-04-03"`.
3. Under `"answers"`, add or change that person's line:

   ```json
   "Patrick": "Open",
   ```

4. Commit the change.

GitHub republishes in a minute or two. Anyone who already has the page open sees the change without reloading, because the page checks for new answers every minute.

## What you can type

| Answer | Shows as |
| --- | --- |
| `Open` | green |
| `Soft no` | yellow |
| `Firm no` | red |
| anything else, such as `Coachella` | yellow, under that word |
| no line for that person | no answer yet |

To put someone back to "no answer", delete their line.

## Rules that keep the file valid

- Names must match the `"people"` list exactly, including capitals.
- Every line inside a block ends with a comma except the last one.
- Dates are written `YYYY-MM-DD` and are the Saturday of the weekend.

If the file has a typo, the page keeps showing the last good version and says so at the top. An answer filed under a name that is not in `"people"` is called out the same way.

## Other edits

- **Add a person:** add the name to `"people"`. They show as "no answer" until they have lines under `"answers"`.
- **Add a weekend:** copy one `{ "sat": ... }` block inside `"weekends"` and change the date.
- **Add a note:** fill in `"note"` for that weekend (a holiday, a festival). `"plans"` works the same way.
- **Change which month shows:** set `"showMonth"` to `"2027-05"` for May, or delete that line to show every weekend. The depth chart is worked out from whichever weekends are showing.
- **Rename the page:** change `"title"` in `data.json`. The link preview text lives in the `og:` lines at the top of `index.html`.

## What is in here

- `index.html`: the page, with its styles and script. No build step.
- `data.json`: the people, the weekends, and every answer.
- `fonts/`: Big Shoulders Display and Hanken Grotesk, both under the SIL Open Font License 1.1 (license texts are in the folder).
- `DESIGN.md`: the colors, type and layout rules the page follows.
- `poster.jpg` and `preview.jpg`: the header art and the image that shows when the link is texted. `art-source/poster.html` draws both (`python3 art-source/render.py` from that folder re-renders them).

## Headshots

`data.json` has a `photos` list that maps a name to a file in `headshots/`
(for example `"Chad": "headshots/chad.webp"`). Anyone without a photo gets a
circle with their initial. To add one, drop a square image into `headshots/`
and add the name to `photos`.

## Layout changes

When `index.html` changes, bump `BUILD` in it and `build` in `data.json` to the
same new value. Open pages see the new `build` on their next refresh and reload
themselves with a `?v=` link, so nobody gets stuck on a cached old layout.

## Handicaps

Handicaps are not in `data.json`. Anyone on the page can pick their own (0 to 25),
and it saves to the `bp_handicaps` table in the Sceen Supabase project. The page's
public key can only read that table and change the `handicap` column of its 15 rows;
it can't add, delete or rename anyone. Adding a new guy to the roster means adding
his name to that table's name check and inserting his row.

## Order

The roster follows the order of `people` in `data.json`: Jack, then Josh, then
everyone else A to Z.

## Player cards

Tap a face or name to open a TV-style player card. It uses `cutouts/` (each guy
with no backdrop), his first school's logo and colors (`c1`, `c2` in `schools`),
his live handicap, `last` for the last name, and `hometown` (falls back to his job
until a hometown is filled in).

## Trip dates

Each weekend is keyed by its Saturday (`sat`), but the page shows the whole trip,
starting `tripStartsDaysBeforeSat` days earlier (2 = Thursday). So `2027-04-03`
shows as Apr 1-4, Thu to Sun.

## Calendar

The April section is a calendar. Trip options (any weekend that isn't a festival for
everyone) show in green from Thursday to Sunday. Festivals come from
`calendar.events` in `data.json` (`name`, `from`, `to`) and show in yellow. If a
festival lands on a trip option, the page says so under the trips.
