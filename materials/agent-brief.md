# Agent brief - shared by every fan-out page of learn-appsflyer-with-phoebe

You are writing ONE static HTML session page. No servers, no npm, no git. **If your target file
already exists on disk, do not write it; report that and stop.** Write the file, then reply with its
path and one line of coverage. No HTML in your reply. Never launch other agents.

R = `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-appsflyer-with-phoebe`

## Read first, in this order

1. Your outline: `R/materials/outlines/<a2..b7>.md`. It is the scope; do not add Parts.
2. The template page for YOUR track. Copy its structure, classes, SVG grammar and quiz markup
   EXACTLY, including 4 options per question:
   - Leader track (a2-a6, no code, no account): `R/courses/a1-what-a-measurement-partner-does.html`
   - Builder track (b2-b7): `R/courses/b1-sdk-integration-and-test-devices.html`
   - `R/courses/b8-the-validation-and-metrics-bench.html` shows how bench numbers are quoted.
3. The source map `R/materials/official-course-map.md`: the case (section 1), verified facts F1-F27
   (section 2), the bench (3), the bench canon (4: every number a page may print), seams, and the
   citation appendix (9: the ONLY article ids and titles you may cite).
4. The digests your outline names, in `R/materials/sources/digest-*.md`. Each fact there carries a
   verbatim quote from the saved article. Quote ONLY text that appears inside double quotes in a
   digest or in the map, word for word, and keep quotes short. A digest line marked "NOT STATED"
   means AppsFlyer's page does not say it: teach the uncertainty, never fill it from memory.
5. Builder pages: your script and its REAL output, to paste verbatim:
   `R/materials/buildalong/<script>` and `R/materials/buildalong/outputs/<script>.txt`.

## Nobody has an AppsFlyer account

These pages were written without logging in to AppsFlyer. So:
- Every dashboard path, setting or screen is "shown, from the official docs": say so in the
  sentence or the box label. Never describe a screen as if you clicked it. Never invent a menu path.
- SDK, link and API text goes in a `prompt-box good` labelled "★ Shown, from the AppsFlyer developer
  docs (...)" or "★ Shown, from the AppsFlyer help center (...)", with method names, parameter names
  and URLs copied EXACTLY from the digest. Never write SDK code that the digest does not contain.
- Local runs go in boxes labelled "★ Run locally (DuckDB 1.5.3)" (b2: "★ Run locally (Node 22)"),
  with the SQL or code followed by the real output pasted from the outputs file. Trim trailing
  spaces; never change a number. Never print a `materials/` path on a page: say "the constructed
  CSV files".
- Premium features (Data Locker, Push API, Protect360, Cohort raw data and anything a digest calls
  premium) get the plain words "premium feature" at first mention. Never quote a price.
- The AppsFlyer Learning Portal is NOT mentioned on fan-out pages (a1 and the landing page do it).

## Page skeleton (keep every component, exactly as in your template)

toolbar (crumb EXACTLY `<a href="../index.html">learn-appsflyer-with-phoebe</a> / Leader session N of 6`
or `/ Builder session N of 8`, #toggle-all, #zoom-toggle) · masthead (eyebrow "Learn AppsFlyer with
Phoebe · Leader track · Session N of 6" or "... · Builder track · Session N of 8", h1 with one
`<span class="accent">`, .sub, .chip-row: level chip as your outline says, two audience chips as in
your template, time chip "45 min", .agenda a1-a4 with flex styles) · main.wrap · section#intro (Part 0
"Where we start", .lede, .legend pills exactly as the template, .callout.win "★ What you walk out
with tonight.") · 3 Parts, each `section.section#part-N` (klabel "Part N · covers ...", h2,
`.tag.concept "N min live"`, `.lede`, ONE figure, 2 `details.card` accordions with `.mode.live` or
`.mode.self`, `.mini`, `.caret ▶`, and a `.callout.example` with `span.ex-pill` "Real world") ·
section#demo-1 Build-along (`.tag.demo "★ 22 min · everyone builds"`, .lede, ONE figure,
`.steps > .step` each a bold instruction, most with a `.prompt-box.good` + `span.label`; then one
`.prompt-box.bad` and one `.callout.tip`) · section#exercise Homework (h2 "Before session N+1", ol of
4; last session of a track: "After the last session") · section#quiz (the line "Clear all three and
leader session N gets stamped in your passport." or "builder session N"; 3 x
`.quiz-q data-answer="0-based index"`, `p.qtext`, 4 x `button.qopt` "A · ...", `p.qwhy`; one
`p.quiz-score`; vary the correct letter across the three) · section#official, h2 EXACTLY "What this
session teaches, and where it came from", `.covered > .covered-row` (pill solid ✓ or light ◐ + name +
note in the form "<Article title>, support.appsflyer.com article <id>, read 10 December 2026"), then
the `.mono` line EXACTLY "Every fact on this page, and its verification tier, is recorded in the
course's source map." · section.cheat#cheatsheet (h3 "Leader session N cheat sheet <span>· pin
this</span>" or "Builder session N ...", .grid-2 of six .cheat-item) · `.callout.next` with `.nx-pill`
"Next session" · footer.pagefoot · scripts.

Head: copy the template's social meta block with this page's own title, description and url
(`https://phoebefu6.github.io/learn-appsflyer-with-phoebe/courses/<file>`; og:image stays
`https://phoebefu6.github.io/learn-appsflyer-with-phoebe/assets/og-cover.png`);
`<title>Leader session N · Title - learn appsflyer with phoebe</title>` (or Builder);
`<link rel="stylesheet" href="../assets/style.css?v=1">`. Nothing else external.

Scripts at the end of body: every page `<script src="../assets/app.js?v=1"></script>`. ONLY a2 and
a5 also load, before app.js and in this order, `../assets/appsflyer-bench-data.js?v=1` then
`../assets/appsflyer-bench.js?v=1`, and carry ONE empty mount: a2 `<div id="af-window-mini"></div>`,
a5 `<div id="af-gap-mini"></div>` (the script fills it; write nothing inside). Put it where your
outline says.

First `details.card` in the FIRST Part is `open`; no other. Sentence case headings. Warm
practitioner voice, concrete, never dry: explain to a smart colleague who has never opened
AppsFlyer. Inside prompt-boxes escape `&` `<` `>`. The templates run 330 to 400 lines; match their
depth, never collapse whitespace or drop a component.

## Hard rules (a violation is rework)

- NEVER an em dash or en dash anywhere (prose, code, aria-labels, comments). Hyphen only. A quote
  that contains one gets a hyphen.
- No meta text: never "this course", "in this course", "the course teaches". Name the session
  ("Leader session 5", "builder session 8") or say "these pages". The one exception is the fixed
  `.mono` line.
- Attribution "by Phoebe Fu". Never "built with" a tool.
- Kettle & Co is CONSTRUCTED: say "constructed" at first mention and in every figure title or note
  that shows its numbers. Its facts are FIXED in map section 1. People are roles only: the marketing
  lead, the brand manager, the finance partner, the mobile developer, the data team of three
  analysts. NEVER invent a person's name, a new campaign, a new media source or a new number.
- Every Kettle number on a page must be in map section 4 or in your build-along output file, in
  the same format (1,630 with a comma in prose; £4,354.04; 118.5%). Do not compute new numbers,
  differences or percentages yourself unless your outline gives them.
- Real-world callouts are constructed composites and say so ("A constructed composite: ..."). Never
  name a real company's incident, never give a statistic in them.
- Cite ONLY article ids and titles from map section 9. Never cite an id from memory.
- AppsFlyer's fraud product is Protect360 (premium feature). The flag rule on the bench is OURS;
  never call it Protect360 and never state Protect360's blocking thresholds (not published).
- Never state a fact about AppsFlyer pricing, plans' prices or market share.
- NEVER the words "lottery", "lotteries", "bet", "betting", "gamble", "gambling", "casino", "wager".
  NEVER the bullet "✗" in prose lists (only the `prompt-box bad` label). No Chinese terms.
- Seams: one line and a link, never teach. Attribution modelling, incrementality, MMM ->
  https://phoebefu6.github.io/learn-marketing-attribution-with-phoebe/ ; channel planning and
  marketing KPIs -> https://phoebefu6.github.io/learn-marketing-analytics-with-phoebe/ ; in-product
  funnels and retention analysis -> https://phoebefu6.github.io/learn-product-analytics-with-phoebe/ ;
  pipeline monitoring -> https://phoebefu6.github.io/learn-data-observability-with-phoebe/ ; SQL ->
  https://phoebefu6.github.io/learn-sql-with-phoebe/ .
- No new CSS classes (only classes in the templates), no element ids beyond the section ids and the
  mini mount. No `<style>` outside figures. No inline colours outside figures except the agenda flex.
- Bench link, where your outline asks for it: `b8-the-validation-and-metrics-bench.html#bench`.

## Figure grammar (hand-drawn, every figure; copy a template figure's defs and style block)

Palette, ONLY these hexes: ink #0B1730 · muted #4A566B · deep #0E3A8A (text) · indigo #1757C2 (fill;
white text allowed on it) · brand blue #3A86FF (fill ONLY, ink text on it) · mid #2E77F0 (strokes
only) · soft #A9C8FF · tint #EEF4FF · blue50 #DCE9FF · faint #B8C2D4 · hairline #E3E8F1 · coral
#FF6E6E (fill only, ink text on it) · coral ink #A3222A (text) · coral50 #FFEFEF · #FFFFFF · reds
#991B1B #FEF2F2 #FCA5A5 only for a wrong-way panel. NEVER #3A86FF, #2E77F0 or #FF6E6E as a text
fill; NEVER white text on #3A86FF or #FF6E6E. No dark panels.

- `<figure class="zoomable">` > `<svg viewBox="0 0 880 H" xmlns="http://www.w3.org/2000/svg" role="img"
  aria-label="the data in words, not the shapes">` > `<defs>` + `<style>` + content, then
  `<figcaption>🔍 Click to zoom - takeaway</figcaption>`. Grow H, never W.
- A prefix unique per figure for every class and id: `<page><letter>`, e.g. `a2a`, `b5c` (a, b, c
  for Parts 1-3, d for the build-along). defs exactly as the templates: wobble filter `PSk`, hachure
  `PHc`, arrowhead `PAr`. ALL shapes inside ONE filtered `<g>` with ink stroke 2; ALL `<text>`
  outside it, never below 11px. Text classes as the templates (.PH 800 12px ink, .PL 600 12px ink,
  .PS 400 11px muted, .PA 700 11px deep, .PN 400 12px muted, .PV 800 15-16px, .PW white on indigo
  only, .PM monospace 11px ink).
- Coral ONLY for the one thing the figure is about; brand blue or blue50 for a secondary highlight;
  hachure for "organic" or "the data". Arrows reference their OWN figure's marker id.
- Lines and arrows must not pass through text; stop them at box edges and keep labels 8px clear of
  any line. Painted rects must not overlap unless one fully contains the other. Text stays inside
  its box: max chars = (box width - 24) / 7 at 12px, / 6.4 at 11px, / 6.8 for monospace 11px; a
  full-width note stays under 115 chars; H clears the last text by 14px. Two text lines are at least
  14px apart. Never put text on top of a hachured rect unless it is .PH (800 weight).
- Draw the MECHANISM (a click falling outside a window, a postback losing its identifiers, a row
  being counted twice), never decoration, never a mascot.

## Footer chains and session titles

Footer left: "Leader session N of 6 · learn-appsflyer-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a>" (Builder: "Builder session N of 8 · ...").
Footer right: `<a href="prev.html">← Previous: Title</a> &nbsp;·&nbsp; <a href="next.html">Next: Title →</a>`; leader 6 ends `<a href="../index.html">Course home →</a>`.

Leader chain: a1-what-a-measurement-partner-does.html "What a measurement partner does" ->
a2-who-gets-the-install.html "Who gets the install" ->
a3-the-event-and-revenue-contract.html "The event and revenue contract" ->
a4-what-privacy-took-away.html "What privacy took away" ->
a5-can-i-trust-this-number.html "Can I trust this number" ->
a6-reading-roas-cohorts-and-ltv.html "Reading ROAS, cohorts and LTV".
Builder chain: b1-sdk-integration-and-test-devices.html "SDK integration and test devices" ->
b2-attribution-links-onelink-and-deep-linking.html "Attribution links, OneLink and deep linking" ->
b3-in-app-events-revenue-and-server-to-server.html "In-app events, revenue and server-to-server" ->
b4-skan-and-consent-in-the-data.html "SKAN and consent in the data" ->
b5-getting-the-data-out.html "Getting the data out" ->
b6-reconciling-installs-and-events.html "Reconciling installs and events" ->
b7-fraud-signals-in-raw-data.html "Fraud signals in raw data" ->
b8-the-validation-and-metrics-bench.html "The validation and metrics bench".

## Before you report

1. Run `python3 R/materials/quote-check.py R/courses/<your file>`. Every MISS must be either your own
   sample text (a message someone says, a label) or fixed to the verbatim source wording. Prefer to
   put your own sample sentences in single quotes or no quotes so the checker stays clean.
2. grep your page for: the em dash, the en dash, "this course", "lottery", "Learning Portal",
   "materials/". All must be 0.
3. Count `<details` vs `</details>`, `<section` vs `</section>`, `<figure` vs `</figure>`, `<svg` vs
   `</svg>`, `<text` vs `</text>`, `<div` vs `</div>`; they must balance. The file must end with
   `</html>`.
4. Check no #3A86FF, #2E77F0 or #FF6E6E is a text `fill` in your figure `<style>` blocks, and every
   figure id prefix is unique on the page.
Fix before reporting. Report: path, line count, the quote-check line, and anything in the outline
you could not source (say what you taught instead).
