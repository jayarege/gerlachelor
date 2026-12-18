# Bachelor party weekends

The Gerlachelor: Jack's bachelor party in Cabo. One roster, then an April calendar. Live page: https://gerlachelor.com/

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

## Home screen, golf and polls (Dec 18, 2026)

- `index.html` is now a home screen with three cards: Roster (`#roster`, the old roster and April calendar), Golf (`#golf`) and Polls (`#polls`). Card art lives in `cards/` and is drawn by `cards.py` (kept outside the repo) from the poster palette and the tux cutouts.
- Golf and polls read and write five Supabase tables in the same project as handicaps: `bp_rounds`, `bp_round_players`, `bp_scores`, `bp_polls`, `bp_votes`. The publishable key can add rounds, set teams, enter or change strokes, post polls and vote. It cannot delete rounds, scores or polls, rename keys, or use names outside the 15 on the roster. Caps: 12 rounds, 60 polls.
- Golf format: best ball. Teams are set per round (2 or 3 guys each). Net uses each guy's HCP from the roster, rounded, with strokes given by hole handicap (a standard order unless the round has its own `si`). Net/gross toggle, team scorecards (front and back nine stacked), individual board, and a Weekend tab once there are 2+ rounds.
- Live updates use Supabase Realtime (supabase-js 2.120.1 from jsdelivr). If that can't connect, the page re-checks every 15 seconds. Scores that fail to save are kept and retried when the phone is back online.
- "Who are you?" is remembered per phone in localStorage (`gerlachelor-me`). It's the honor system.
- To remove test or junk data, delete rows in the Supabase dashboard (or ask Claude).

## Name claims (Dec 18, 2026)

- First visit on a phone shows the 14 groomsmen with "Who are you?" (Jack is never in the picker). Tapping a face claims that name for this phone: the phone keeps a random key in localStorage (`gerlachelor-claim`), and `bp_claims` stores only its SHA-256. The page cannot read `bp_claims`.
- Every write goes through checked functions: `bp_vote`, `bp_add_poll`, `bp_set_score` (your own score or your teammates' in that round), `bp_add_round`, `bp_set_teams`, `bp_set_handicap` (your own only). Direct insert/update/delete on the bp_ tables is revoked for the publishable key.
- The admin phone (opened `/#admin`, key in `gerlachelor-admin`, hash in `bp_admin`) is Jack, can act for anyone, delete polls (`bp_delete_poll`) and reset a guy's name (`bp_reset_claim`) from the Who are you sheet.
- If a guy loses his name (new phone, cleared Safari, or a home-screen web app, which has its own storage), reset it from the admin phone and he claims it again.
