# Official course map: learn-appsflyer-with-phoebe

"AppsFlyer for Marketing Attribution". Bucket data, difficulty 2, audience both. Two tracks, 14 sessions x 45 min:
Leader a1-a6 (no account, no code: judges the setup and the numbers) and Builder b1-b8 (no account: browser plus
local Python or DuckDB on constructed rows; b8 is the bench). Builder spine, in Phoebe's order: implementation
(b1, b2), data collection (b3, b4, b5), data validation (b6, b7), metric building and analytics (b8).

**Fast-moving product. Re-verify the changelog before delivery** (section 6 lists the dated changes already in
flight). Everything below was read on 2026-12-10.

## 0. Evidence tiers (use these words on pages)

- **read at source**: I or a digest agent read the official page text on 2026-12-10. Help Center articles were read
  through the Help Center public API (`support.appsflyer.com/api/v2/help_center/en-us/articles/<id>.json`); pages
  cite the human URL `https://support.appsflyer.com/hc/en-us/articles/<id>`. Raw text: `materials/sources/hc-<id>.txt`.
  Developer hub pages (`dev.appsflyer.com`) were fetched directly: `materials/sources/dev-*.txt`.
- **marketing page**: appsflyer.com glossary (CTIT). Read at source, but a marketing page, say so.
- **reported**: anything not read at source. There is almost none; where a digest says NOT STATED, the page says
  "the documentation read does not say" and never fills the gap from memory.
- **constructed**: Kettle & Co and every row, count, price and person in it.
- **our reading / our rule**: an inference or a threshold of ours (for example the 20% hijack threshold, "users in
  the cohort" as the ARPU denominator, the simple attribution rule behind the window lever).

Per-article verified facts with verbatim quotes live in six digests (agents MUST read the ones named for their
session): `materials/sources/digest-implementation.md`, `digest-events.md`, `digest-privacy-retargeting.md`,
`digest-data-delivery.md`, `digest-metrics.md`, `digest-discrepancies-fraud.md`. The lead re-read at source:
207447053, 208338403, 115002587066, 115005995229, 207447003, 207040726, the formula table of 207040496 and the
field rows of 208387843 quoted below.

## 1. The running case (constructed; every page that uses it says "constructed")

**Kettle & Co**: the fictional direct-to-consumer tea brand already used in four sibling courses. Reused, never
contradicted:
- From learn-marketing-analytics: a DTC tea brand, currency pounds, the constructed quarter Q3 2026; people are
  ROLES, never names: a marketing lead, a brand manager, a BD lead, a finance partner, an ops lead, and a data team
  of three analysts; channels paid search, paid social (Meta), creators, affiliate, organic search, PR, email.
- From learn-market-sizing and learn-pricing-analytics: Kettle & Co is entering Japan, prices in yen; the 100 g tin
  sells at 1,800 yen; tea subscriptions exist.
- From learn-sales-pipeline-analytics: the office-tea B2B arm (not used here).

New here (fixed; do not vary):
- Kettle & Co launches a mobile app for subscriptions and reorders: **"Kettle & Co: Tea Club"**. Android app ID
  `co.kettleandco.teaclub`; iOS app ID `id1620000042`; bundle ID `co.kettleandco.teaclub`. UK first (2026-08-01),
  Japan from 2026-08-15. App currency **GBP**; the Japan storefront charges **JPY**. App time zone Europe/London
  (UTC+1 during the window). Re-attribution window left at the documented default, 90 days.
- People (roles only): the marketing lead (owns the install campaigns and reads the dashboards), the data team of
  three analysts (owns exports, validation and the metric layer), and one new role: **the mobile developer** (owns
  the SDK and the event calls). The finance partner asks for ROAS.
- Media sources (the `media_source` values in the rows): `Facebook Ads` (self-reporting network), `Apple Search Ads`
  (self-reporting network, iOS only), `steepmedia_int` and `brewreach_int` (two FICTIONAL ad networks with the
  documented `_int` suffix style; never say they are real companies), `Email` (owned, through a OneLink link),
  `teabox_qr` (owned: a OneLink QR code printed on the insert in every tea tin), and organic (empty `media_source`).
- Campaigns (8): `uk_subscribe_prospecting`, `jp_launch_matcha`, `uk_creators_boost` (all Facebook Ads),
  `uk_brand_search` (Apple Search Ads), `uk_autumn_blend_cpi` (steepmedia_int), `jp_launch_cpi` (brewreach_int),
  `reorder_reminder` (Email), `tin_insert_qr` (teabox_qr).
- Event plan (8 names): `af_complete_registration`, `af_start_trial`, `af_add_to_cart`, `af_initiated_checkout`,
  `af_purchase`, `af_subscribe` (all documented predefined names) plus two custom events `reorder_tapped` and
  `brew_timer_started`. Revenue rides on `af_purchase` and `af_subscribe` in `af_revenue` with `af_currency`;
  every order carries `af_order_id`. Subscription: 14 GBP or 2,600 JPY a month; the renewal is sent
  server-to-server by Kettle's backend. Baskets: 8.50 to 40 GBP, or 1,800 to 7,200 JPY.
- Constructed fixed exchange rates used by the bench: 1 GBP = 190 JPY, 1 USD = 0.80 GBP (AppsFlyer itself converts
  with hourly market rates; say so).
- How the rows reached the data team (this explains the defects): the marketing lead downloaded the **installs**
  report from the Export data page (app time zone), an analyst pulled **in-app events** with Pull API (UTC by
  default), the Reinstalls report was loaded into the same installs table, two exports overlapped on 1 and 2
  September, an old Android build sends purchases without `af_currency`, the backend re-sends some orders
  server-to-server, and nobody ingested cost for the creators campaign.

Files: `materials/data/installs.csv`, `in_app_events.csv`, `touches.csv`, `store_downloads.csv`, `cost.csv`
(documented snake_case column names; `event_revenue_gbp` is our name for the selected-currency revenue column the
dictionary lists as `event_revenue_xxx`; `touches.csv` and `install_app_store = kettle_direct_apk` are constructed
conveniences: a real account does not export every losing touch).

## 2. Verified facts the Leader pages lean on (read at source unless marked)

Attribution model (207447053; updated 2026-11-03):
- F1 An install is recorded and attributed "after the user downloads and launches the app": "the timestamp of an
  app install is the first launch. In contrast, ad networks use the engagement time and App stores use the download time."
- F2 Result is a non-organic media source or organic; "users installing organically aren't attributed at all".
- F3 Methods table: Referrer (Android), Device ID matching, Probabilistic modeling, Preload, SKAdNetwork (attributed
  by Apple), Apple Search Ads (attributed by Apple), Deep link (re-engagements only).
- F4 Priority: "AppsFlyer prioritizes clicks over impressions, and deterministic over probabilistic methods."
  "In cases where both a click and an impression occur, the click always prevails".
- F5 Device ID matching "is the primary attribution method on iOS, but requires ATT consent"; install referrer "is
  the primary method for Android attribution".
- F6 Self-reporting networks: at first launch AppsFlyer "queries the relevant SRNs using the unique device ID of the
  new install"; examples named: Meta ads, Snapchat, Google Ads.
- F7 Click-through: default 7 days, range 1-30 days (probabilistic: up to 24 hours, adaptive). "A seven-day click
  lookback window is regarded as the industry standard." View-through: default 1 day, range given as 0-24 hours in
  this article and 1-24 hours in 208338403. Engaged click: default 2 days, range 1-7 days.
Lookback windows (208338403): F8 link parameters `af_click_lookback`, `af_viewthrough_lookback`. F9 SRN default
click windows in days: Google 30, Meta ads 7, Snapchat 28, X Ads 14, Apple Search Ads 30, Oath 7; view-through 24
hours for each. F10 "Each SRN has its own default lookback. We recommend matching the lookback window value in
AppsFlyer with the SRN's value to minimize discrepancies." F11 "[Until Dec 15, 2021, the upper bound was 7 days]"
for view-through.
Re-attribution (115002587066; updated 2026-12-09): F12 default 90 days, range 1-24 months, set in App Settings.
F13 A reinstall inside the window "is NOT attributed - it doesn't appear on the dashboard, nor on the data" and
"NO install postback is sent"; a reinstall after a retargeting engagement inside the window is a re-attribution.
F14 iCloud restore is neither an install nor a reinstall.
Organic vs non-organic (115005995229): F15 "Uses last-click attribution: Last ad interaction gets credit" and
"Only one media source is credited per install." Organic reasons include "install was attributed by a different MMP first".
Loyal user (207447003): F16 default: "opens it a further 3 times" after the first open; configurable per app.
Store discrepancies (207040726): F17 the two tables (store vs AppsFlyer): install definition (download vs first
launch; "About 90% of mobile app downloads result in at least one launch, but this can vary significantly"),
record date, time zone (AppsFlyer default UTC), reinstalls inside the window; AppsFlyer more: SDK added in an
update (shows as organic), device ID reset fraud, out-of-store installs and pre-installs, reinstall after the window.
Cohort formulas (207040496): F18 "Average eCPI ... Cost / attributions"; "ARPU: Revenue / unique users";
"Retention rate: On day number of unique users who opened the app / conversions * 100"; "ROI: (Revenue - cost) /
cost * 100"; "ROAS: Revenue / cost * 100". Day 0 is the calendar install day (digest-metrics).
Field dictionary (208387843; edited 2026-12-08): F19 `appsflyer_id` "A unique ID generated by the SDK when the app
is installed on a device ... A new ID is generated if the app is deleted and installed again." F20 `install_time`
"UA: First launch after install." F21 `attributed_touch_type` values "click, download, impression, pre-install";
`attributed_touch_time` "time of the touch we attributed to". F22 `media_source`: "The empty string is used for
organic data." F23 `event_revenue` "Value of revenue using Event Revenue Currency"; `event_revenue_usd`: "Data
Locker: always USD; Export page: selected currency; Pull API selectable: USD or selected using
&currency=preferred". F24 time zones per tool: "Export data page: app-selected time zone ... Data Locker: UTC".
F25 `device_download_time` "always displays as UTC". F26 `customer_user_id` "A unique app user ID, set by the app
owner." F27 names have two spellings: the "Name" column (snake_case, Data Locker and Push API) and the "Field name"
column (display names such as "Install time", Export page and Pull API).
Everything else (events, S2S, OneLink, SKAN, ATT, AAP, delivery tools, discrepancies, fraud, dashboards): the digests.

Headline facts from the digests the Leader track repeats (check the digest before quoting):
- `af_revenue` is the only parameter counted as revenue; negative values allowed; missing `af_currency` defaults
  to USD; currency is a 3-letter ISO 4217 code (digest-events).
- SDK events: the only deduplication is an identical event from the same `appsflyer_id` within 10 seconds; S2S
  events are never deduplicated (digest-events).
- S2S: `POST https://api3.appsflyer.com/inappevent/{app_id}`; `eventTime` in UTC (digest-events).
- CUID: set before `start` to attach it to the install; events before it is set do not carry it; no directly
  identifying data (digest-implementation).
- SKAN: conversion value 6 bits, 0-63; SKAN 4 windows 0-2 days (one table in the article says 1-2), 3-7 and 8-35 days; no user-level identifiers
  (digest-privacy-retargeting). ATT values in the `ATT` field. AAP restricts user-level data for non-consenting
  iOS 14.5+ users on paid media; aggregates remain.
- Raw data: Export page (app time zone and currency), Pull API (UTC and USD by default, 1M rows per call, 90 days),
  Data Locker (premium; UTC; hourly; S3, GCS, Azure, BigQuery, Snowflake), Push API (premium), Master API.
- LTV vs activity: "Installs are neither LTV nor activity" (digest-metrics).
- Fraud benchmarks AppsFlyer publishes: "Normal Conversion Rates are between 0.5% to 35%"; "Over 60 minutes values
  should be around 30%. Suspect sources who have more than 50%"; "Over 5 hours values should be around 20%. Suspect
  sources who have more than 40%"; glossary: hijacking shows "the first 3-10 seconds after the click". Protect360's
  own blocking thresholds are not published.

## 3. The bench (b8) and the two mini widgets

One engine, `assets/appsflyer-bench.js`, one data file, `assets/appsflyer-bench-data.js` (238 KB, json.dumps).
Python reference `materials/bench_ref.py`; node runner `materials/run-bench-node.js`; `materials/compare-canon.py`
compares 3,230 values and fails a planted 0.1% fault. Generator `materials/build_kettle_rows.py` (seed 20261210).
Page API: `window.APPSFLYER_BENCH.setRung(id)` with ids raw, dedup, currency, timezone, fraud; `.setLever("lookback",
1-30)`, `.setLever("vt", true|false)`, `.setBreak("cur_app"|"ev_date"|"no_reattr", bool)`, `.setAnti(bool)`,
`.reset()`. Mini widgets: `#af-window-mini` on a2 (`window.APPSFLYER_WINDOW.set(days, vt)`), `#af-gap-mini` on a5
(`window.APPSFLYER_GAP.all(true)`).

What is real and what is modelled (say it on the page):
- Real computation: every count, join, conversion and formula runs in the browser on the shipped rows.
- Constructed: the rows. Modelled and labelled on the widget: the attribution lever (last click inside the window,
  else last impression inside 24 hours if view-through is on, else organic; one window for every source), the fixed
  exchange rates, the fraud flag rule (two published benchmarks plus one threshold of ours), and re-attributing
  flagged installs to the next touch. None of this is Protect360.
- ARPU uses the installs in the cohort as "unique users" (our reading of the documented formula).
- Retention uses app-open days per install (61 day bits), eligible only where day N falls inside the extract.
- Time-zone rung: the installs file is in the app time zone (UTC+1), the events in UTC, so events up to an hour
  after install look as if they came before it. Aligning moves day-level numbers (retention by a tenth of a point),
  never totals. Teach that honestly: it is the smallest rung on the ladder and the easiest to detect.
- Join fan-out: on the raw rung a duplicated install row doubles its user's revenue (join on `appsflyer_id`).

Lessons the numbers carry (all in section 4): the raw rows say ROAS 1097.3%; validated, 118.5%. The source that
looks best raw, `brewreach_int` at 6115.7%, is the hijack-shaped one and keeps no install of its own once flagged.
Deduplication moves ROAS only to 1070.0%; the currency fix is the big one (206.6%); the flagged sources take it to
118.5% and move organic share from 16.6% to 41.1%. "Treat missing currency as app currency" still leaves 872.4%.

## 4. Bench canon (generated by materials/print-canon.py; pages quote ONLY these values, in these formats)

### 4.1 Rows delivered (constructed, seed 20261210)

- 1,750 install rows (1,630 unique installs + 58 exact duplicates + 62 reinstall rows), 6,789 in-app event rows, 1,610 touch rows.
- Window 2026-08-01 to 2026-09-30 (61 days). App currency GBP, app time zone Europe/London (UTC+1 all window). Fixed constructed rates: 1 GBP = 190 JPY, 1 USD = 0.80 GBP.

### 4.2 Stage 1 - Validate (found = planted on every counted check)

| Check | Found | Planted | Note |
|---|---|---|---|
| Duplicate install rows (same appsflyer_id and install_time) | 58 | 58 |  |
| Duplicate purchase rows (same af_order_id) | 64 | 64 |  |
| Revenue rows tagged USD (no af_currency sent) | 51 | 51 | 14 from Japan, 37 from the UK |
| Revenue rows in JPY (not the app currency) | 196 | 196 |  |
| af_purchase rows with no af_revenue | 23 | 23 |  |
| Event rows whose name is not in the event plan | 41 | 41 |  |
| Events stamped before their own install | 1,266 | 1,266 | 0 remain once installs are moved to UTC |
| Install rows whose calendar day changes when moved to UTC | 33 | 33 |  |
| Reinstall rows inside the re-attribution window | 62 | 62 |  |
| Installs on the source with the click-flooding shape (steepmedia_int) | 280 | - | 240 planted flooded installs plus the source's genuine ones |
| Installs 10 seconds or less from click (brewreach_int) | 130 | 130 |  |
| Paid campaigns with no cost rows | 1 | 1 | uk_creators_boost |

Click-to-install time by media source (one row per install, default windows):

| Media source | Installs | 10 s or less | Over 60 min | Over 5 h | Installs per 100 clicks | Flag |
|---|---|---|---|---|---|---|
| Facebook Ads | 550 | 0.0% | 25.1% | 10.6% | 3.63 | - |
| Apple Search Ads | 150 | 0.0% | 29.3% | 14.7% | 12.00 | - |
| steepmedia_int | 280 | 0.0% | 90.4% | 86.4% | 0.09 | click-flooding shape |
| brewreach_int | 180 | 72.2% | 5.6% | 1.1% | 37.74 | hijack-style spike |
| Email | 110 | 0.0% | 70.9% | 64.5% | no paid clicks | - |
| teabox_qr | 90 | 0.0% | 21.1% | 0.0% | no paid clicks | - |

Store console against AppsFlyer: store downloads 1,856 (Google Play 878, App Store 978) - never opened or not yet opened 207 (planted 207) - reinstalls 62 + downloaded before the window 2 + out-of-store Android 41 = AppsFlyer installs 1,630. Gap 226 (12.2% of store downloads); 88.8% of downloads opened inside the window.

### 4.3 Stage 2 - the ladder (default levers: click lookback 7 days, view-through on)

| Rung | Installs | Non-organic | Organic share | Revenue | eCPI | ROAS | ROI | ARPU | Day 1 | Day 7 | Day 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1. Raw rows as delivered | 1,750 | 1,433 | 18.1% | £62,388.15 | £3.93 | 1097.3% | 997.3% | £35.65 | 40.7% | 18.4% | 9.6% |
| 2. Deduplicated | 1,630 | 1,360 | 16.6% | £59,975.96 | £4.15 | 1070.0% | 970.0% | £36.80 | 42.0% | 19.1% | 10.0% |
| 3. Currency fixed | 1,630 | 1,360 | 16.6% | £16,722.20 | £4.15 | 206.6% | 106.6% | £10.26 | 42.0% | 19.1% | 10.0% |
| 4. Time zone aligned | 1,630 | 1,360 | 16.6% | £16,722.20 | £4.15 | 206.6% | 106.6% | £10.26 | 42.1% | 19.2% | 10.0% |
| 5. Flagged sources excluded | 1,630 | 960 | 41.1% | £16,722.20 | £6.70 | 118.5% | 18.5% | £10.26 | 42.1% | 19.2% | 10.0% |
| Anti-lever (count every row, skip validation) | 1,750 | 1,433 | 18.1% | £62,388.15 | £3.58 | 1125.5% | 1025.5% | £35.65 | 40.7% | 18.4% | 9.6% |

Cost is £4,354.04 on every rung (the campaign uk_creators_boost has no cost rows and is left out of eCPI, ROAS and ROI; the anti-lever treats it as free). Event rows counted: 6,789 raw, 6,725 after deduplication.

By media source, rung 1 (raw):

| Media source | Installs | Cost | Revenue | eCPI | ROAS | ROI | ARPU | Day 7 | Notes |
|---|---|---|---|---|---|---|---|---|---|
| Facebook Ads | 586 | £2,616.02 | £22,478.94 | £5.50 | 812.3% | 712.3% | £38.36 | 17.3% | one campaign has no cost |
| Apple Search Ads | 154 | £780.02 | £2,264.00 | £5.07 | 290.2% | 190.2% | £14.70 | 25.9% |  |
| steepmedia_int | 286 | £616.02 | £3,347.80 | £2.15 | 543.5% | 443.5% | £11.71 | 17.3% |  |
| brewreach_int | 191 | £341.98 | £20,914.62 | £1.79 | 6115.7% | 6015.7% | £109.50 | 10.1% |  |
| Email | 119 | - | £2,596.80 | n/a | n/a | n/a | £21.82 | 19.8% |  |
| teabox_qr | 97 | - | £1,716.66 | n/a | n/a | n/a | £17.70 | 28.9% |  |
| organic | 317 | - | £9,069.33 | n/a | n/a | n/a | £28.61 | 18.9% |  |

By media source, anti-lever:

| Media source | Installs | Cost | Revenue | eCPI | ROAS | ROI | ARPU | Day 7 | Notes |
|---|---|---|---|---|---|---|---|---|---|
| Facebook Ads | 586 | £2,616.02 | £22,478.94 | £4.46 | 859.3% | 759.3% | £38.36 | 17.3% |  |
| Apple Search Ads | 154 | £780.02 | £2,264.00 | £5.07 | 290.2% | 190.2% | £14.70 | 25.9% |  |
| steepmedia_int | 286 | £616.02 | £3,347.80 | £2.15 | 543.5% | 443.5% | £11.71 | 17.3% |  |
| brewreach_int | 191 | £341.98 | £20,914.62 | £1.79 | 6115.7% | 6015.7% | £109.50 | 10.1% |  |
| Email | 119 | - | £2,596.80 | n/a | n/a | n/a | £21.82 | 19.8% |  |
| teabox_qr | 97 | - | £1,716.66 | n/a | n/a | n/a | £17.70 | 28.9% |  |
| organic | 317 | - | £9,069.33 | n/a | n/a | n/a | £28.61 | 18.9% |  |

By media source, rung 4 (time zone aligned):

| Media source | Installs | Cost | Revenue | eCPI | ROAS | ROI | ARPU | Day 7 | Notes |
|---|---|---|---|---|---|---|---|---|---|
| Facebook Ads | 550 | £2,616.02 | £4,102.80 | £5.95 | 112.0% | 12.0% | £7.46 | 17.7% | one campaign has no cost |
| Apple Search Ads | 150 | £780.02 | £1,968.50 | £5.20 | 252.4% | 152.4% | £13.12 | 26.7% |  |
| steepmedia_int | 280 | £616.02 | £3,067.50 | £2.20 | 498.0% | 398.0% | £10.96 | 17.3% |  |
| brewreach_int | 180 | £341.98 | £1,027.24 | £1.90 | 300.4% | 200.4% | £5.71 | 10.8% |  |
| Email | 110 | - | £2,233.00 | n/a | n/a | n/a | £20.30 | 21.6% |  |
| teabox_qr | 90 | - | £1,450.82 | n/a | n/a | n/a | £16.12 | 27.6% |  |
| organic | 270 | - | £2,872.34 | n/a | n/a | n/a | £10.64 | 21.6% |  |

By media source, rung 5 (flagged sources excluded):

| Media source | Installs | Cost | Revenue | eCPI | ROAS | ROI | ARPU | Day 7 | Notes |
|---|---|---|---|---|---|---|---|---|---|
| Facebook Ads | 610 | £2,616.02 | £4,362.76 | £5.23 | 122.0% | 22.0% | £7.15 | 16.8% | one campaign has no cost |
| Apple Search Ads | 150 | £780.02 | £1,968.50 | £5.20 | 252.4% | 152.4% | £13.12 | 26.7% |  |
| steepmedia_int | 0 | £616.02 | £0.00 | n/a | 0.0% | -100.0% | n/a | n/a | flagged |
| brewreach_int | 0 | £341.98 | £0.00 | n/a | 0.0% | -100.0% | n/a | n/a | flagged |
| Email | 110 | - | £2,233.00 | n/a | n/a | n/a | £20.30 | 21.6% |  |
| teabox_qr | 90 | - | £1,450.82 | n/a | n/a | n/a | £16.12 | 27.6% |  |
| organic | 670 | - | £6,707.12 | n/a | n/a | n/a | £10.01 | 18.2% |  |

By campaign, rung 5:

| Campaign | Media source | Installs | Cost | Revenue | eCPI | ROAS |
|---|---|---|---|---|---|---|
| uk_subscribe_prospecting | Facebook Ads | 300 | £1,860.02 | £1,871.50 | £6.20 | 100.6% |
| jp_launch_matcha | Facebook Ads | 200 | £756.00 | £1,318.76 | £3.78 | 174.4% |
| uk_creators_boost | Facebook Ads | 110 | no cost on file | £1,172.50 | n/a | n/a |
| uk_brand_search | Apple Search Ads | 150 | £780.02 | £1,968.50 | £5.20 | 252.4% |
| uk_autumn_blend_cpi | steepmedia_int | 0 | £616.02 | £0.00 | n/a | 0.0% |
| jp_launch_cpi | brewreach_int | 0 | £341.98 | £0.00 | n/a | 0.0% |
| reorder_reminder | Email | 110 | owned, no media cost | £2,233.00 | n/a | n/a |
| tin_insert_qr | teabox_qr | 90 | owned, no media cost | £1,450.82 | n/a | n/a |

LTV view against activity view, rung 5:

| Month | Media source | Cost | LTV revenue | Activity revenue | ROAS (LTV) | ROAS (activity) |
|---|---|---|---|---|---|---|
| 2026-08 | Facebook Ads | £1,222.51 | £2,104.52 | £1,085.43 | 172.1% | 88.8% |
| 2026-08 | Apple Search Ads | £418.60 | £1,059.50 | £568.00 | 253.1% | 135.7% |
| 2026-08 | steepmedia_int | £315.37 | £0.00 | £0.00 | 0.0% | 0.0% |
| 2026-08 | brewreach_int | £118.71 | £0.00 | £0.00 | 0.0% | 0.0% |
| 2026-08 | all paid | £2,075.19 | £3,164.02 | £1,653.43 | 152.5% | 79.7% |
| 2026-09 | Facebook Ads | £1,393.51 | £1,085.74 | £2,104.83 | 77.9% | 151.0% |
| 2026-09 | Apple Search Ads | £361.42 | £909.00 | £1,400.50 | 251.5% | 387.5% |
| 2026-09 | steepmedia_int | £300.65 | £0.00 | £0.00 | 0.0% | 0.0% |
| 2026-09 | brewreach_int | £223.27 | £0.00 | £0.00 | 0.0% | 0.0% |
| 2026-09 | all paid | £2,278.85 | £1,994.74 | £3,505.33 | 87.5% | 153.8% |

### 4.4 Break buttons (each on rung 5, alone)

- **Treat missing currency as app currency**: 15 results change. Head: installs 1,630, organic share 41.1%, revenue £71,034.86, eCPI £6.70, ROAS 872.4%, ROI 772.4%, ARPU £43.58, day 7 19.2%.
- **Group revenue by event date and call it LTV**: 6 results change. Head: installs 1,630, organic share 41.1%, revenue £16,722.20, eCPI £6.70, ROAS 118.5%, ROI 18.5%, ARPU £10.26, day 7 19.2%.
- **Ignore the re-attribution window**: 19 results change. Head: installs 1,692, organic share 41.8%, revenue £16,722.20, eCPI £6.46, ROAS 118.5%, ROI 18.5%, ARPU £9.88, day 7 18.4%.
  With the event-date break on, all-paid ROAS reported as LTV reads 79.7% for 2026-08 and 153.8% for 2026-09 (true LTV 152.5% and 87.5%).

### 4.5 Levers (shown on rung 4, time zone aligned, so the two flagged sources are still in)

| Setting | Non-organic | Organic share | eCPI | ROAS |
|---|---|---|---|---|
| click lookback 1 day, view-through on | 1,062 | 34.8% | £5.30 | 153.4% |
| click lookback 3 days, view-through on | 1,173 | 28.0% | £4.84 | 171.4% |
| click lookback 7 days, view-through on | 1,360 | 16.6% | £4.15 | 206.6% |
| click lookback 14 days, view-through on | 1,371 | 15.9% | £4.10 | 206.9% |
| click lookback 30 days, view-through on | 1,405 | 13.8% | £3.98 | 212.1% |
| click lookback 7 days, view-through off | 1,300 | 20.2% | £4.40 | 200.7% |

Installs by media source as the lever moves (rung 4):

| Media source | 1 day | 7 days (default) | 30 days | 7 days, view-through off |
|---|---|---|---|---|
| Facebook Ads | 533 | 550 | 568 | 490 |
| Apple Search Ads | 143 | 150 | 150 | 150 |
| steepmedia_int | 69 | 280 | 307 | 280 |
| brewreach_int | 180 | 180 | 180 | 180 |
| Email | 47 | 110 | 110 | 110 |
| teabox_qr | 90 | 90 | 90 | 90 |
| organic | 568 | 270 | 225 | 330 |

## 5. Per-session coverage (outlines with part-by-part detail: materials/outlines/<id>.md)

| Page | File | Title (accent word in brackets) | Digest(s) to read | Covers | Not on the page |
|---|---|---|---|---|---|
| a1 | a1-what-a-measurement-partner-does.html | What a [measurement partner] does | lead's F1-F6, F15, F17 | one app, three counts (store download, ad network engagement, AppsFlyer first launch); what an MMP is and is not; where it sits between app, ad networks and warehouse; organic vs non-organic | attribution modelling theory (sibling) |
| a2 | a2-who-gets-the-install.html | Who gets the [install] | F3-F15; digest-privacy-retargeting (retargeting) | methods and priority, click over view, windows and defaults, SRN windows, re-attribution, retargeting and double attribution; MINI WINDOW LEVER live | Markov, Shapley, MMM (sibling) |
| a3 | a3-the-event-and-revenue-contract.html | The event and [revenue contract] | digest-events; digest-implementation (CUID) | what a leader demands from the app team: names, `af_revenue` + `af_currency`, CUID, one owner; what goes wrong when the contract is loose (bench numbers) | tracking-plan design (sibling) |
| a4 | a4-what-privacy-took-away.html | What [privacy] took away | digest-privacy-retargeting | ATT, SKAN conversion values and postback delay, AdAttributionKit named, AAP: which rows vanish, which aggregates survive | Android Privacy Sandbox (no article found) |
| a5 | a5-can-i-trust-this-number.html | Can I [trust] this number | digest-discrepancies-fraud | documented discrepancy causes (stores, Google Analytics, Meta, Google Ads); fraud types and signals; what Protect360 covers and withholds; MINI GAP SPLITTER live | a Firebase discrepancy article (none found) |
| a6 | a6-reading-roas-cohorts-and-ltv.html | Reading ROAS, cohorts and [LTV] | digest-metrics; digest-data-delivery (premium tags) | LTV vs activity, eCPI / ARPU / retention / ROI / ROAS as documented, loyal users, premium features, leader scorecard | CLV models (sibling) |
| b1 | b1-sdk-integration-and-test-devices.html | SDK integration and [test devices] | digest-implementation 3-6 | dev key, app ID, init/start on Android and iOS as documented, debug log, ATT wait, SDK Integration Tests page, test devices, why the re-attribution window hides repeat installs | Gradle and CocoaPods install lines (not read) |
| b2 | b2-attribution-links-onelink-and-deep-linking.html | Attribution links, OneLink and [deep linking] | digest-implementation 1, 8; F8 | link anatomy and parameters, lookback parameters, OneLink template, Unified Deep Linking statuses, deferred deep link payload; build-along parses and audits Kettle's links | iOS UDL code (page not read) |
| b3 | b3-in-app-events-revenue-and-server-to-server.html | In-app events, revenue and [server-to-server] | digest-events | predefined events and parameters, revenue rules, CUID timing, S2S endpoint and required fields, uninstall measurement; build-along audits the event plan | receipt validation in depth |
| b4 | b4-skan-and-consent-in-the-data.html | SKAN and [consent] in the data | digest-privacy-retargeting | conversion value as 6 bits, SKAN 4 windows, postback delay, the ATT field, what AAP removes from raw data; build-along encodes and decodes a conversion-value schema | Conversion Studio setup in depth |
| b5 | b5-getting-the-data-out.html | Getting the [data out] | digest-data-delivery; F19-F27 | Export page, Pull API, Push API, Data Locker (BigQuery destination), Master API; the field dictionary; display names vs snake_case; plan gates; build-along loads and profiles the two reports | warehouse modelling (siblings) |
| b6 | b6-reconciling-installs-and-events.html | Reconciling installs and [events] | F12-F13, F17, F23-F25; digest-events | duplicates, missing currency, time zone and install-day drift, reinstalls inside the window, store gap, event-plan conformance | data-quality tooling (sibling) |
| b7 | b7-fraud-signals-in-raw-data.html | Fraud signals in [raw data] | digest-discrepancies-fraud | CTIT distributions, click flooding, install hijacking, device farms as documented; what can and cannot be seen without Protect360 | Protect360 thresholds (withheld) |
| b8 | b8-the-validation-and-metrics-bench.html | The validation and [metrics bench] | section 3-4 | THE BENCH + capstone: validated rows to eCPI, ROAS, ROI, ARPU, retention, LTV vs activity; the one-page readout for the marketing lead | - |

Build-along outputs that pages quote were really run and are pinned in `materials/buildalong/` (script + output
file per session; tool versions in each output header).

## 6. Re-verify before delivery (dated changes read on 2026-12-10)

Teach the dashboards as they stand (My Dashboards) and the documented FORMULAS as the durable part.
- 46643660055057: Events, Overview and Activity dashboards inaccessible after 2026-06-30; replaced by My Dashboards templates.
- 37857170718481: Retention dashboard removed, Activity redirected (2025-10-01).
- 45887523041425: Cohort and Activity metrics now on My Dashboards infrastructure.
- 49896622875537: Master API and Pivot activity KPIs move to the My Dashboards pipeline on 2026-10-15 (up to 3% variance; `facebook` becomes `Facebook Ads`).
- 43193300429201: aggregated LTV data kept 25 months (from 2026-04-01).
- 42133487071121: legacy receipt validation deprecated (stated sunset 2026-09-07).
- 20509378973457: S2S moved to `api3` with an S2S key.
- 45424430660497: Data Locker Advanced Reports (Beta).
- Developer hub now lists SDK 7 beside SDK 6 for Android and iOS; the init and start calls quoted were read on the
  pages as served on 2026-12-10 without a version label.

## 7. Seams (teach only our side; one link each, absolute URLs)

| Sibling | They own | We own |
|---|---|---|
| learn-marketing-attribution-with-phoebe | attribution MODELLING: first and last touch theory, Markov, Shapley, MMM, geo-lift | AppsFlyer's documented last-touch rules and windows as a product; no model maths |
| learn-product-analytics-with-phoebe | tracking-plan design, activation, feature adoption | the AppsFlyer event contract only (names, revenue parameters, CUID) |
| learn-marketing-analytics-with-phoebe | who owns what between data and marketing, funnel reading | the mobile measurement tool |
| learn-customer-retention-with-phoebe | CLV models, churn, RFM | retention rate and LTV as AppsFlyer defines them |
| learn-ecommerce-metrics-with-phoebe | commerce metric definitions | the app-install side only |
| learn-sql / learn-data-warehouse / learn-gcp | SQL, modelling, BigQuery | raw-data delivery routes named; no warehouse modelling |
| learn-data-observability-with-phoebe (learn-data-quality does not exist) | data-quality theory and tooling | validation checks specific to MMP raw data |
| planned Firebase and BigQuery courses (no repos yet) | Firebase events and BigQuery in depth | one line each, no link; do not pre-teach |

## 8. Not covered (say so where relevant)

Web, PC, console and CTV measurement; Audiences; the incrementality product; creative optimisation; SKAN Conversion
Studio configuration in depth; partner-by-partner integration setup; Privacy Sandbox on Android (no article found on
2026-12-10); a dedicated Firebase discrepancy article (none found); exact Protect360 thresholds (withheld by
AppsFlyer); the customer-only AppsFlyer Learning Portal (elevate.appsflyer.com, login-walled; it is the official
self-study route for customers and its content was not read); pricing and contract terms.

Premium features carry a plain "premium feature" tag wherever taught: Data Locker, Push API, raw-data Pull API,
Protect360, ROI360, Master API, Cohort API, Audiences. The digests record how each article words its own plan note
(several articles do not state a plan at all: say "the article read does not state the plan").

## 9. Citation appendix (form to use on pages: "<Article title>, support.appsflyer.com article <id>, read 10 December 2026")

- ROI360 guide - cost and revenue data. https://support.appsflyer.com/hc/en-us/articles/10515748254609 (page updated 2026-11-20). read at source.
- Set up re-attribution window. https://support.appsflyer.com/hc/en-us/articles/115002587066 (page updated 2026-12-09). read at source.
- In-app events - Overview. https://support.appsflyer.com/hc/en-us/articles/115005544169 (page updated 2026-12-09). read at source.
- Troubleshooting discrepancies in AppsFlyer dashboards and reports. https://support.appsflyer.com/hc/en-us/articles/115005600889 (page updated 2026-12-09). read at source.
- About organic and non-organic installs. https://support.appsflyer.com/hc/en-us/articles/115005995229 (page updated 2026-11-03). read at source.
- Bulletin: Upgrading the AppsFlyer S2S API. https://support.appsflyer.com/hc/en-us/articles/20509378973457 (page updated 2026-12-09). read at source.
- Registering test devices. https://support.appsflyer.com/hc/en-us/articles/207031996 (page updated 2026-12-09). read at source.
- Customer User ID field (CUID). https://support.appsflyer.com/hc/en-us/articles/207032016 (page updated 2026-11-24). read at source.
- Retargeting attribution guide. https://support.appsflyer.com/hc/en-us/articles/207033786 (page updated 2026-12-09). read at source.
- Pull API aggregate data. https://support.appsflyer.com/hc/en-us/articles/207034346 (page updated 2026-12-09). read at source.
- Push API streaming raw data. https://support.appsflyer.com/hc/en-us/articles/207034356 (page updated 2026-10-14). read at source.
- Server-to-server events API for mobile (S2S-mobile). https://support.appsflyer.com/hc/en-us/articles/207034486 (page updated 2026-12-09). read at source.
- Cohort and retention dashboard. https://support.appsflyer.com/hc/en-us/articles/207040496 (page updated 2026-12-02). read at source.
- ROI360 cost aggregation overview. https://support.appsflyer.com/hc/en-us/articles/207040526 (page updated 2026-11-29). read at source.
- Resolve AppsFlyer App stores discrepancies. https://support.appsflyer.com/hc/en-us/articles/207040726 (page updated 2026-11-03). read at source.
- About a loyal user. https://support.appsflyer.com/hc/en-us/articles/207447003 (page updated 2026-12-09). read at source.
- AppsFlyer attribution model. https://support.appsflyer.com/hc/en-us/articles/207447053 (page updated 2026-11-03). read at source.
- Activity dashboard. https://support.appsflyer.com/hc/en-us/articles/207602503 (page updated 2026-12-01). read at source.
- Set up lookback windows. https://support.appsflyer.com/hc/en-us/articles/208338403 (page updated 2026-11-03). read at source.
- Raw data field dictionary. https://support.appsflyer.com/hc/en-us/articles/208387843 (page updated 2026-12-09). read at source.
- Create deep linking and redirection links for your campaigns with OneLink. https://support.appsflyer.com/hc/en-us/articles/208874366 (page updated 2026-12-09). read at source.
- Raw data reporting overview. https://support.appsflyer.com/hc/en-us/articles/209680773 (page updated 2026-12-09). read at source.
- Master API - user acquisition metrics via API. https://support.appsflyer.com/hc/en-us/articles/213223166 (page updated 2026-11-26). read at source.
- Protect360 anti-fraud guide. https://support.appsflyer.com/hc/en-us/articles/218254203 (page updated 2026-12-09). read at source.
- My Dashboards. https://support.appsflyer.com/hc/en-us/articles/23461861877009 (page updated 2026-12-09). read at source.
- Testing the SDK integration for marketers. https://support.appsflyer.com/hc/en-us/articles/360001559405 (page updated 2026-12-09). read at source.
- Pull API raw data. https://support.appsflyer.com/hc/en-us/articles/360007530258 (page updated 2026-12-09). read at source.
- SKAdNetwork (SKAN) solution guide. https://support.appsflyer.com/hc/en-us/articles/360011420698 (page updated 2026-12-09). read at source.
- ATT implications (iOS 14+) and deprecation of LAT. https://support.appsflyer.com/hc/en-us/articles/360014090597 (page updated 2026-12-09). read at source.
- Data Locker - cloud service setup. https://support.appsflyer.com/hc/en-us/articles/360017603577 (page updated 2026-12-09). read at source.
- Apply Aggregated Advanced Privacy framework. https://support.appsflyer.com/hc/en-us/articles/360018515798 (page updated 2026-12-09). read at source.
- Recommended eCommerce app events. https://support.appsflyer.com/hc/en-us/articles/360019347957 (page updated 2026-11-10). read at source.
- Bulletin: Activity and Retention dashboard deprecation. https://support.appsflyer.com/hc/en-us/articles/37857170718481 (page updated 2026-12-09). read at source.
- About the Enhanced attribution model. https://support.appsflyer.com/hc/en-us/articles/41442782045073 (page updated 2026-11-03). read at source.
- Bulletin: Legacy Receipt validation is deprecated. https://support.appsflyer.com/hc/en-us/articles/42133487071121 (page updated 2026-12-09). read at source.
- Bulletin: Aggregated LTV data availability. https://support.appsflyer.com/hc/en-us/articles/43193300429201 (page updated 2026-12-09). read at source.
- Send SKAN and AdAttributionKit postback copies directly to AppsFlyer (iOS 15+). https://support.appsflyer.com/hc/en-us/articles/4402320969617 (page updated 2026-12-09). read at source.
- SKAN Conversion Studio. https://support.appsflyer.com/hc/en-us/articles/4403727223185 (page updated 2026-12-09). read at source.
- Measure uninstalls. https://support.appsflyer.com/hc/en-us/articles/4408933557137 (page updated 2026-12-09). read at source.
- In-app events - Event structure. https://support.appsflyer.com/hc/en-us/articles/4410481112081 (page updated 2026-12-09). read at source.
- Meta ads discrepancies. https://support.appsflyer.com/hc/en-us/articles/4410481130641 (page updated 2026-12-09). read at source.
- Data Locker advertiser reports. https://support.appsflyer.com/hc/en-us/articles/4410643856657 (page updated 2026-12-09). read at source.
- Google Analytics integration - Discrepancies. https://support.appsflyer.com/hc/en-us/articles/4413026674833 (page updated 2026-10-28). read at source.
- Google Ads (AdWords) - FAQ and discrepancies. https://support.appsflyer.com/hc/en-us/articles/4417303339921 (page updated 2026-10-28). read at source.
- About Data Locker Advanced Reports. https://support.appsflyer.com/hc/en-us/articles/45424430660497 (page updated 2026-11-10). read at source.
- Bulletin: Cohort and Activity metrics update in My Dashboards. https://support.appsflyer.com/hc/en-us/articles/45887523041425 (page updated 2026-12-09). read at source.
- Bulletin: Event, Overview, and Activity dashboards deprecation. https://support.appsflyer.com/hc/en-us/articles/46643660055057 (page updated 2026-12-09). read at source.
- Bulletin: Activity data update in Master API and Pivot. https://support.appsflyer.com/hc/en-us/articles/49896622875537 (page updated 2026-12-09). read at source.
- Integrate SDK (Android), AppsFlyer developer hub. https://dev.appsflyer.com/hc/docs/integrate-android-sdk. read at source.
- Integrate SDK (iOS), AppsFlyer developer hub. https://dev.appsflyer.com/hc/docs/integrate-ios-sdk. read at source.
- In-app events (Android), AppsFlyer developer hub. https://dev.appsflyer.com/hc/docs/in-app-events-android. read at source.
- Unified Deep Linking (Android), AppsFlyer developer hub. https://dev.appsflyer.com/hc/docs/dl_android_unified_deep_linking. read at source.
- S2S events API v3 reference, AppsFlyer developer hub. https://dev.appsflyer.com/hc/reference/s2s-events-api3-post. read at source.
- Click to install time (CTIT), AppsFlyer glossary. https://www.appsflyer.com/glossary/ctit/. marketing page, read at source.
- Brand colours: CSS of https://www.appsflyer.com/ (theme presets), read 2026-12-10. No public brand or press-kit colour page was found (404 on /brand, /brand-guidelines, /media-kit, /company/press-kit).
- Could not be found on 2026-12-10 (never fill from memory): a dedicated Firebase discrepancy article, an Android Privacy Sandbox article, exact Protect360 thresholds.
