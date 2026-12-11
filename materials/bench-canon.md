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
