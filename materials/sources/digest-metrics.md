# Digest: metrics and dashboards (LTV vs activity, Cohort, loyal user, Activity, My Dashboards, ROI360, bulletins)

Source: local text copies of official AppsFlyer help articles in this folder, read 2026-12-10. Every fact below is backed by the quoted text. Quotes are verbatim except that long dashes in the source are written as hyphens (house rule), and table cells are joined with "/". "NOT STATED" means the article text in this folder does not say it. Short articles and bulletins carry fewer than 12 facts because the source is that short.

---

## Troubleshooting discrepancies in AppsFlyer dashboards and reports
- Article id: 115005600889
- URL: https://support.appsflyer.com/hc/en-us/articles/115005600889
- UPDATED: 2026-12-09T14:11:39Z (EDITED 2025-12-18)

1. LTV definition (summary): "LTV data is related to installs that occurred during a specified date range."
2. Activity definition (summary): "Activity data is events that occurred during a specified date range."
3. Grouping definition, LTV: "Post-install event data grouped by user acquisition date is referred to as lifetime value (LTV)."
4. Grouping definition, activity: "Post-install event data grouped by event date is referred to as activity."
5. Installs are neither. "Note: Installs are neither LTV nor activity."
6. LTV excludes earlier installers. "If a user converted/installed the app before the specified date ... they don't show in LTV dashboards and reports."
7. Activity ignores install date. "It doesn't matter if the users converted/installed the app outside of the date range."
8. LTV use: "LTV data is a tool that shows the quality of users from different media sources."
9. Activity use: "to see how many purchase events were performed by all app users during a specific month"
10. The worked illustration is a train analogy, not a numeric example. "As the train passes, you see only the actions performed by the passengers" (activity); boarding one car "is the install" and leaving "is an uninstall" (LTV).
11. Same-to-same checklist: platform, app IDs, filters, currencies, timezones, data freshness, aggregate vs raw, LTV vs activity. "Is the data LTV or activity?"
12. Rule of thumb: "All aggregated data reports are LTV-based, and all raw data reports are activity-based."
13. LTV-based (table): Overview dashboard, My Dashboards, SKAN Overview, Protect360 installs, Events dashboard, Custom dashboard, Retention, Cohort, Aggregate data performance reports, Retargeting reports.
14. Activity-based (table): Protect360 in-app events, Activity dashboard, Raw data reports, Protect360 fraud prevention reports.
15. Both (table): "Master API-campaign performance KPIs / Both" and "Pivot table / Both".
16. Two differences to neutralise: "Activity data includes events from installs that happened before the date range." and "LTV data includes events that happened after the date range."
17. LTV out of raw data, step 1: "Set the current day as the last day of the date range (difference 2 solved)."
18. LTV out of raw data, step 2: "Use the Install time column to filter out installs prior to the first day of the date range"
19. Activity out of LTV: "Select media sources that started sending installs within the specified date range"
20. Small gaps remain. "Minor differences between similar sources are still possible due to differences in report generation time."
21. Geo meaning differs: dashboards use "the geo where the install occurred", raw data "the geo where the event occurred".
22. External platforms show activity data. "The vast majority of data sources, including Google and Apple, display activity data"
23. Meta exception: "Meta Ads offers partial LTV data, limited to 28 days following the install."
24. Reconcile event counts against Activity views. "always compare them against the Activity dashboard or the Activity view in My Dashboards"
25. Three raw reports to pull: "Non-organic in-app events / Retargeting in-app events / Organic in-app events".
26. Dedup rule for retargeting: "filter the field Is primary attribution = True in your raw data"
27. Why: an event is attributed to "The retargeting media source (primary attribution)" and "The media source that drove the original install (secondary attribution)".

### NOT STATED in this article
- NOT STATED: a numeric worked example of LTV vs activity (only the train analogy).
- NOT STATED: any tolerance percentage for an acceptable discrepancy.

### Changes / dated notes
- No dated notices. File header: EDITED 2025-12-18, UPDATED 2026-12-09. Note: the table still lists the Overview, Events, Activity and Retention dashboards, which other bulletins deprecate.

---

## Cohort and retention dashboard
- Article id: 207040496
- URL: https://support.appsflyer.com/hc/en-us/articles/207040496
- UPDATED: 2026-12-02T13:27:58Z (EDITED 2026-06-03)

### Concepts
1. What it is: "groups app users by acquisition date. Perform performance analysis across user life cycles (LTV)."
2. Path: "Analyze > Cohort & Retention."
3. Granularity options: "Hours / Days / Weeks / Months".
4. Period 0 definition: "The conversion period is referred to as 0 (Hour 0, Day 0, Week 0, or Month 0)."
5. Period 1 definition: "The next period after the conversion is referred to as 1"
6. Day 0 in the example: "Cohort day 0 is the install day."
7. Calendar-based, not timestamp-based. "cohort days, weeks, and months are based on the calendar day, week, or month"
8. Hours are floored. "cohort hours are rounded down to the nearest hour"
9. Why other networks differ: "a day is the 24-hour post-install period after the install timestamp"
10. Maximum periods: 72 hours, 180 days, 156 weeks, 36 months. "For day granularity the maximum number of post-conversion days is 180."
11. Max query range: "60 days for daily granularity, 60 hour for hourly, 12 months for monthly, and 26 weeks for weekly"
12. View types: Unified, User acquisition, Retargeting.
13. Unified keeps the retargeting event only. "events where is_primary_attribution=true"
14. UA view excludes reinstalls by default. "Performance data from installs (reinstalls excluded unless specially enabled)"
15. Trend types: "User lifetime performance" and "KPI by attribution time" (max 5 cohort periods for the latter).
16. Cumulative vs On day: "Cohort 3 shows totals for Cohort periods 0-3" vs "the metrics of Cohort period 3 only".
17. Minimum cohort size is a user setting, default 1. "Minimum cohort size: Set the minimum cohort size ... [Default=1]"
18. Default grouping: "[Default: Media Source]". "All means the top 100 apps in your account."
19. Partial data definition: "partial data occurs on any day where the cohort day > current date-conversion date"
20. Partial mode: "Cost data updates 6 times a day on average every four hours." Complete mode: "Data is updated daily and available a few minutes after midnight."

### Metric definitions and formulas (copied exactly)
21. Installs: "Number of installs during the selected time range"
22. Attributions: "Number of installs, re-engagements, and re-attributions during the selected time range"
23. Cost: "Campaign cost reported to AppsFlyer via click or API" (not available for retargeting view or hours granularity)
24. Average eCPI: "Average effective cost per install (attribution): Cost / attributions"
25. Revenue: "Revenue reported to AppsFlyer (cumulative or on day, depending on your setting)"
26. ARPU: "Average revenue per user: Revenue / unique users"
27. Sessions count: "number of times the app is launched, brought to the device foreground, or other measurement set by the developer"
28. Retention: "Retention rate: On day number of unique users who opened the app / conversions * 100"
29. ROI: "Return on investment: (Revenue - cost) / cost * 100"
30. ROAS: "Return on ad spend: Revenue / cost * 100"
31. Uninstalls count: "Number of app users who install the app and later uninstall the app (relevant for user acquisition only)."
32. IAE unique users: "Number of unique users who perform the in-app event"
33. IAE conversions (cumulative): "In-app event conversion rate: Cumulative number of unique users performing the IAE / conversions * 100"
34. eCPA: "Effective cost per action (event): Cost / Cumulative number of unique users performing the InApp event"
35. Worked reading example: "on day 10 for instance that 36.27% of the cohort users attributed to the Facebook Ads media source performed a purchase"

### Limits, time zone, currency, freshness, retention
36. Time zone: app-specific, falling back to "UTC +0" when apps differ or a time zone changed in the period.
37. "Weekly and monthly data will be displayed in UTC timezone"
38. Currency: "All apps need to use the same currency. If they don't, USD is used."
39. Cost only with attributions. "cost data is included only if there is an associated attribution"
40. Keyword cost quirk: "AppsFlyer doesn't report cost data for keywords that contain uppercase letters"
41. CSV: "Maximum 10,000 rows." and "Limit of 10 CSV exports per minute and 100 per day (per user)."
42. Queries: "Limit of 20 data queries per minute and 500 per day (per user)."
43. Tables: "Tables display up to 200 rows." Charts show "the top 5 or 10".
44. Freshness: "Real-time" with exceptions "Cost, ad revenue, and uninstall metrics update Daily."
45. Uninstalls clock: "Uninstalls are calculated once a day using the UTC clock."
46. Weekly/monthly: "Real-time data is not available."
47. History: "Daily cohort: 2 years / Weekly/monthly cohorts: 3 years"
48. Organic users are included by default. "Organic users, by default, are included in Cohort reports."
49. Deleted installs are invisible. "installs from SRNs that were deleted due to data retention policies or GDPR deleted installs"
50. Cumulative revenue can fall. "because of negative revenue, for example, from return events"
51. Agencies: limited to one app, own traffic, no organic; "Hybrid accounts can't access Cohort." Ad networks: "Not available".
52. Filters: "When filtering by campaigns, you can select up to 100 values." Events dropdown: "The top 1,000 in-app events (by event count)".

### NOT STATED in this article
- NOT STATED: ARPPU (no such metric appears).
- NOT STATED: a privacy threshold or enforced minimum cohort size (the only minimum is the user setting, default 1).
- NOT STATED: a formula for uninstall rate or for sessions per user beyond the descriptions; a click-to-install conversion rate metric.
- NOT STATED: an explicit sentence defining "users"; the formulas divide by "unique users" (ARPU) and by "conversions" (retention, IAE conversion).

### Changes / dated notes
- "Agency transparency / Available starting January 10, 2021"
- Reinstall post-events treated as unattributed organic: "They're included only as of May 26, 2024."
- "Monthly session data is only available from the first of September 2021 onwards" (retargeting and unified)
- Week/month: unique users, retention and conversion rate "not available if the data includes installs from before November 2022"; "Historical data is only available from the year 2021 and on."
- af_ad_revenue unique users unavailable "On day" for "October 5, 2022-February 16, 2023".
- File header: EDITED 2026-06-03, UPDATED 2026-12-02.

---

## About a loyal user
- Article id: 207447003
- URL: https://support.appsflyer.com/hc/en-us/articles/207447003
- UPDATED: 2026-12-09T14:16:03Z (EDITED 2025-04-05)

The article is five sentences long, so the fact list is short.

1. Default definition: "a loyal user is a user who after downloading and opening the app for the first time, opens it a further 3 times"
2. It is a default, not fixed. "According to the AppsFlyer default setting"
3. Role: "This is an important KPI for user engagement."
4. Configurable per app. "You can define a loyal user per app by specifying an in-app event trigger."
5. Where: "To change the loyal-user event trigger, see App settings."
6. Suggested alternative: "Users who perform registration or in-app purchases can be more indicative of being loyal users than the default 3 session definition."
7. Cross-reference (Protect360 guide 218254203 words it slightly differently): "The default definition for Loyal users is 3 or more launches of the app."

### NOT STATED in this article
- NOT STATED: a time window for the 3 opens, whether the change is retroactive, the formula for loyal user rate (Master API gives "Loyal users/installs").

### Changes / dated notes
- None. File header: EDITED 2025-04-05, UPDATED 2026-12-09.

---

## Activity dashboard
- Article id: 207602503
- URL: https://support.appsflyer.com/hc/en-us/articles/207602503
- UPDATED: 2026-12-01T13:24:19Z (EDITED 2025-11-24)

1. Scope: "Contains organic and non-organic traffic"
2. Date logic: "Date range relates to the event date and isn't LTV-based."
3. Freshness: current day "Continuous", averages "Daily".
4. Geo filter: "relates to the user location at install time"
5. DAU: "The number of unique users who opened the app at least once during the day." and "DAU is based on sessions."
6. Average DAU worked example: "Average DAU = (10+12+8)/3= 10."
7. MAU (detailed tab): "opened the app at least once during the previous 31 days"
8. MAU (high-level tab): "opened the app at least once during the calendar month"
9. DAU/MAU: "A DAU/MAU rate of 50% means that the average user opened the app on 15 out of the previous 31 days."
10. Revenue: "Revenue consists of in-app purchases (if reported) and ad revenue."
11. ARPDAU formula: "Sum of (Revenue on day [n] / DAU on day [n])]/Number of days."
12. ARPDAU worked example: days of 10/5, 16/4, 30/5 give 2, 4, 6; total 12 over 3 days; "ARPDAU / 4".
13. Average eCPI caveat: "Installs are UA installs and cost is unified (UA and retargeting)."
14. Conversion rate: "Rate of installs from clicks." with "clicks are unified (UA and retargeting)".
15. Average MAU: "a moving average of the days in the selected range where each day looks back 31 days"
16. Summary table: "Displays up to 50 media sources" and "Is sorted by the number of sessions."
17. New vs existing users: "DAUs minus Installs".
18. Averages exclude today. "the average is calculated without including data from the current day"
19. Processing: "Data processing initiates at midnight UTC for the preceding day's data."
20. Ad revenue dating: aggregate-level "under Day 1 (the day the data is pulled)", user-level "under Day 0 (the day the ad displays)".
21. Uninstalls: "Not supported".
22. History: "3 years / High-level tab: 1 year".
23. Display range: "Maximum 2 months."
24. Geo grouping: "Displays up to 62 geos (ranked by top activity sessions)."
25. Case sensitivity: "Facebook" and "facebook" will be treated as separate entities.
26. Agencies: "Agencies don't have access to the Activity dashboard."
27. Do not sum averages across groups. "Average DAU and Average MAU metrics may count the same user under multiple groupings."
28. "There may be discrepancies between ARPDAU in the Activity dashboard and Pivots."
29. High-level tab: twelve-month view with "Monthly gross profit: revenue, cost, gross profit".

### NOT STATED in this article
- NOT STATED: that this dashboard is deprecated (see bulletins 37857170718481 and 46643660055057 below), the time zone used for display, currency rules.

### Changes / dated notes
- "As of February 1, 2025, all activity metrics are unified data (UA and retargeting together)."
- File header: EDITED 2025-11-24, UPDATED 2026-12-01.

---

## My Dashboards (essentials only)
- Article id: 23461861877009
- URL: https://support.appsflyer.com/hc/en-us/articles/23461861877009
- UPDATED: 2026-12-09T01:31:41Z (EDITED 2026-12-08)

### What it is
1. Purpose: "design your own dashboard, adding and customizing widgets, charts, and tables"
2. Direction: "to gradually phase out the need to rely on the Custom dashboard, etc."
3. Widget types: "Table, KPI, Chart, in-app events table, in-app events chart, Event widgets, text, or Custom metric"
4. Chart kinds: "line, Bar, Column, Donut, stacked area, or Combo"
5. Sharing: "keep your dashboard private or share it with other team members"

### Templates
6. Performance Analysis: "ideal for Android apps or other apps that don't have SKAN/SSOT data"
7. Single Source of Truth: for "iOS apps that enabled SSOT".
8. Marketing Overview: "Designed for team leads, CMOs, or other account-level personas"
9. Events: "top events by unique users and revenue ... with up to 4 groupings"
10. Activity View: "Designed for high-level monitoring"
11. Others: Cross-platform, Owned media, Remarketing vs. New Installs, Remarketing Optimization, Retargeting Performance.

### Metric definitions (copied exactly)
12. IPM: "Formula: (Attribution * 1000) / Impressions"
13. Click-to-install rate: "Formula: Attributions / Clicks * 100"
14. CTR: "Formula: Clicks / Impressions"
15. Attributions: "Number of installs, re-engagements, and re-attributions."
16. eCPI: "Formula: Cost / Attributions"
17. CPM: "Formula: (Cost / Impressions) * 1000"; CPC: "Formula: Cost / Clicks"
18. Total revenue: "In-app purchase, subscription, and ad revenue reported to AppsFlyer."
19. Active Users: "The number of users who opened the app at least once within the chosen time range."
20. DAU/MAU: "Formula: Daily active users / Active users in the last 31 days. Only available when viewing in UTC timezone."
21. ARPU: "Formula: Revenue / Unique users (users = attributions)."
22. ROI: "Formula: (Revenue - Cost) / Cost * 100"; ROAS: "Formula: Revenue / Cost * 100"
23. Gross profit: "Formula: Revenue - Cost"
24. Net revenue: "(Net = Gross - store fees - taxes)" from the `af_net_revenue` parameter.
25. Average sessions: "Formula: Sessions / Attributions"
26. Retention rate: "Formula: On day number of unique users with a session / Conversions * 100"
27. Uninstalls rate: "Formula: Uninstalls / Attributions * 100"
28. Event conversion rate: "Formula: Event unique users / Attributions x 100"
29. eCPA: "Formula: Cost / Event unique users"
30. Assisted installs: "Engagements that led to installs eventually attributed to other media sources or campaigns."

### LTV vs activity handling
31. Period "Actual": "User activity within the selected date range, regardless of when the app was installed."
32. Period "LTV": "The lifetime value (LTV) of users who installed the app during the selected date range."
33. Cohort periods: "D0-D180 / Value of users during particular cohort days post-install. D0 is the day of install."
34. Attribution methods: SSOT, Classic attribution, SKAN, Cross-platform.
35. View types: Unified, User acquisition, Retargeting; "The retargeting view doesn't contain any cost-related metrics."
36. Late events: "Late events are in-app events arriving to AppsFlyer between 00:00 and 02:00 UTC." and can show "the previous UTC date".

### Limits, history, freshness
37. LTV history: "LTV metrics has up to 25 months (2 years + 1 month)."
38. Activity history: "3 years for daily metrics / 1 year for monthly metrics"
39. Cohort history: "Cohort metrics include data starting from October 1, 2024." (bulletin 45887523041425 says May 6, 2024 for most cohort metrics; the two sources differ)
40. Cohort date range: "A date range of up to 90 days can be chosen."
41. Activity freshness (Classic): "Web apps: Up to 3.5 hours / CTV, PC, and console apps: Up to 50 minutes / Mobile apps: Up to 70 minutes"
42. "Weekly and monthly data is displayed in UTC timezone."
43. Time zone change: "historical data from before the change is only available when viewing the dashboard in UTC"
44. Apps: "Up to 100 apps can be selected." with only 7 dimensions when more than 5 apps are selected.
45. Filters: "display up to 2,000 values"
46. Tables: "Max columns: 100"; rows "top 50, 100, or 200"; default ranking "by Installs".
47. Export: "Tables containing up to 100,000 rows can be downloaded." and files "remain available for 24 hours".
48. Charts: "Maximum 10 metrics per chart widget" (combo 5).
49. Custom dimensions: "Up to 30 custom dimensions can be created."
50. Geo: "Aggregation by geo is based on the geo where the install occurred."
51. SKAN currency is USD; AppsFlyer attribution uses "App-specific currency".
52. SRN intraday gap: "impressions and clicks from SRNs might be missing from dashboards during the day"
53. Heavy affiliate traffic: NA for some groupings "when daily impressions plus clicks exceed 100 million".

### NOT STATED in this article
- NOT STATED: ARPPU; pricing or plan gating for My Dashboards; a privacy threshold for small cohorts.

### Changes / dated notes
- "After June 30, 2026, the legacy Events, Overview, and Activity dashboards will no longer be accessible."
- Replacement map: Events to "Events template"; Overview to "Performance Analysis or Marketing Overview template"; Activity to "Activity view".
- "From August 1, 2024, assisted installs are available in any timezone."
- Web, CTV, PC and console attribution metrics "migrated between July 21 and August 10, 2026" to a delayed pipeline.
- "Uninstalls metrics for the D0-D180 period include data starting from November 2026."
- Unique users, retention and conversion rate unavailable "if the data includes installs from before November 2022".
- File header: EDITED 2026-12-08, UPDATED 2026-12-09.

---

## ROI360 guide - cost and revenue data
- Article id: 10515748254609
- URL: https://support.appsflyer.com/hc/en-us/articles/10515748254609
- UPDATED: 2026-11-20T01:03:49Z (EDITED 2026-01-14)

The article is a short overview, so the fact list is short.

1. What it is: "ROI360 is a suite of unique cost and revenue reporting tools"
2. Former name: "Previously known as Xpend, the ROI360 cost tools aggregate and report cost data."
3. Attributed cost: "Cost data tied to attribution, clicks, and impressions at the most granular level available."
4. Integrations: "access to more than 80 API integrations"
5. File import: "Cost Import to record cost data not received via API."
6. Agency fees: "Agency fee calculations included in your cost."
7. Cost ETL: "Delivers campaign cost data, updated 4 times daily, to your AWS S3 or GCS bucket"
8. Cost ETL is gated: "* Available with ROI360 advanced package"
9. Free path: "You can also aggregate cost data reported on the attribution link without ROI360."
10. Free path limit: "this method is only for the CPI cost model, not for other models, such as CPA, CPC, and CPM"
11. Revenue scope: "in-app purchases, subscriptions, and ad revenue. Taxes and app store commissions are also included in revenue metrics."
12. In-app purchases: "Automatic reporting of validated in-app purchases, including data for follow-up transactions such as refunds or cancellations."
13. Subscriptions: "including changes, cancellations, and family sharing"
14. Ad revenue: "Access to more than 20 ad revenue partners that connect via API or SDK"
15. Revenue ETL: to "AWS S3 or GCS bucket", also "* Available with ROI360 advanced package".
16. Basic tools outside ROI360: "In-app purchase receipt validation / Subscription revenue measurement / Revenue recording via customized in-app events"

### NOT STATED in this article
- NOT STATED: prices, the name `af_cost_value`, how cost is attributed to days, freshness of API cost (see the next article).

### Changes / dated notes
- None. File header: EDITED 2026-01-14, UPDATED 2026-11-20.

---

## ROI360 cost aggregation overview
- Article id: 207040526
- URL: https://support.appsflyer.com/hc/en-us/articles/207040526
- UPDATED: 2026-11-29T08:35:49Z (EDITED 2026-10-05)

1. Three cost sources: "Records advertising cost by API, Cost Import (CSV file upload), and cost on the attribution link."
2. Cost models: "cost per install (CPI), cost per action (CPA), cost per click (CPC), and cost per mille (CPM)"
3. Free without ROI360: "Cost data on the attribution link" and SRN clicks and impressions data.
4. API cost is gated: "AppsFlyer displays API cost data only for customers with an active ROI360 asset."
5. If ROI360 is off: "the dashboard shows only CPI-based cost data"
6. API method: all models, freshness "Intraday", granularity "Level depends on the integration".
7. API lookback: "AppsFlyer tries to retrieve data up to 7 days back (depending on the media source)"
8. Cost Import: all models, "Up to 4 hours after import", and "You can revert the reported cost and submit corrected data for up to 90 days."
9. Link cost: CPI only, "User-level", "Minimum: real time / Maximum: Up to 4 hours after the link is clicked", "No change possible".
10. API type: "by either Cost API or InCost API (never both)"
11. Time zone: "shows in UTC time zone (default) or according to your app-specific time zone settings"
12. Media source time zone can override. "AppsFlyer uses the media source's time zone"
13. UA classification window: "at least one install, click, or impression within ±10 days of the install date (the date the media source reports the cost)" for Google Ads, DV360, Facebook, TikTok, Apple Search Ads, Aura.
14. Other sources: "on the media source's own processing date. No ±10-day window applies."
15. Matching keys: "AppsFlyer bases matches on the media source, campaign ID, and agency."
16. Unified view: includes cost "regardless of whether installs, clicks, or impressions exist".
17. Worked example: cost on March 15 with activity "between March 5 and March 25" appears "in UA and in Unified".
18. Retargeting view shows no cost. "Retargeting view doesn't display cost. Cost for retargeting displays in the Unified view."
19. Raw tools carry click-level cost only: Push API, raw Pull API, Data Locker show "Raw click data (not aggregated)".
20. "Data Locker Cohort doesn't support cost."
21. Priority order: "The priority from lowest to highest is: Cost on the attribution link > Cost API > Cost Import."
22. Priority is per campaign. "the higher priority wins for the entire campaign"
23. Raw data is untouched by priority. "It doesn't impact attribution link cost data in raw data reports"
24. Changing method is retroactive. "Historical aggregate cost data can change."
25. Cost split, proportional: $100 with 60 iOS and 40 Android installs gives "iOS: $60 / Android: $40".
26. Cost split, equal: no conversions gives "iOS: $50 / Android: $50".
27. Cost split scope: "Google, TikTok, and DV360 cross-platform and web-to-app (W2A) campaigns"
28. Cost without installs: shown as a separate row where "the adset displays as None, and the installs field stays blank".
29. Currency conversion: "AppsFlyer gets the rates from openexchangerates.org." and "updates exchange rates hourly for data up to seven days back".
30. API freshness exceptions: "Intraday (except for Moloco)"; Mintegral "the following day, approximately 4 hours after the previous day ends".
31. Campaign key: "AppsFlyer displays campaigns using the campaign ID as the key."
32. Character limits: `app_id` up to 100, other listed dimensions up to 250, for nine named media sources.
33. No cost for cross-platform engagements. "Cost data isn't available for cross-platform clicks and impressions"

### NOT STATED in this article
- NOT STATED: the parameter name `af_cost_value` (the article says only "cost on the attribution link"; the Pull API default fields list `Cost Model`, `Cost Value`, `Cost Currency`).
- NOT STATED: how long cost history is retained, and ROI360 pricing.
- NOT STATED: the phrase "ingestion" for mobile; "Ad Spend Ingestion using the upload-by-email method" is named only for CTV, PC and console.

### Changes / dated notes
- No dated notices. File header: EDITED 2026-10-05, UPDATED 2026-11-29.

---

## Bulletin: Event, Overview, and Activity dashboards deprecation
- Article id: 46643660055057
- URL: https://support.appsflyer.com/hc/en-us/articles/46643660055057
- UPDATED: 2026-12-09T14:47:46Z (EDITED 2026-10-14)

1. What: "The Events, Overview, and Activity dashboards are getting deprecated as part of the transition to My Dashboards"
2. Warning date: "Starting May 30, 2026 ... a pop up with a link to the corresponding template or view in My Dashboards will appear."
3. Cut-off: "Starting June 30, 2026, the legacy Events, Overview, and Activity dashboards will no longer be accessible."
4. Who: "All advertisers, agencies, and partners using Events, Overview, and Activity dashboards."
5. Events replacement: "For Events data, open the Events template."
6. Overview replacement: "open the Performance Analysis or Marketing Overview template"
7. Activity replacement: "For Activity data, open the Activity view."
8. Saved views: "Existing saved views from the legacy Overview dashboard are being migrated to My Dashboards automatically."
9. Stale views are removed. "saved views that haven't been used within 60 days will be removed"
10. Data is unchanged. "The underlying data is the same. Only the analytics interface is changing."
11. Table limits: "tables with up to 4 groupings and export up to 100,000 rows to CSV"
12. Activity view change: campaigns with sessions "are no longer excluded when they have no lifetime value data".
13. Active users: "View Active Users across a date range without averaged calculations."

### NOT STATED
- NOT STATED: any change to APIs or raw data; whether the Cohort and retention dashboard is affected (it is not named).

### Changes / dated notes
- May 30, 2026 (pop up); June 30, 2026 (no longer accessible). Bulletin edited 2026-10-14.

---

## Bulletin: Activity and Retention dashboard deprecation
- Article id: 37857170718481
- URL: https://support.appsflyer.com/hc/en-us/articles/37857170718481
- UPDATED: 2026-12-09T14:48:09Z (EDITED 2026-03-19)

1. Date: "Starting October 1, 2025"
2. Retention: "The Retention Dashboard will no longer be available."
3. Activity: "The Activity Dashboard will redirect to the new Activity View page in My Dashboards."
4. Fallback at that time: "you can still access the old Activity Dashboard by clicking Go back to legacy activity"
5. Action: "Use My Dashboards to recreate saved views or reports currently based on the Activity or Retention dashboards."
6. Features cited: "Customizable widget layouts / Filterable and savable views / Improved chart options"

### NOT STATED
- NOT STATED: what replaces the Retention dashboard by name (only "Transition to My Dashboards"); any data loss.

### Changes / dated notes
- Effective October 1, 2025. Superseded for Activity by the June 30, 2026 cut-off above.

---

## Bulletin: Cohort and Activity metrics update in My Dashboards
- Article id: 45887523041425
- URL: https://support.appsflyer.com/hc/en-us/articles/45887523041425
- UPDATED: 2026-12-09T14:47:49Z (EDITED 2026-10-14)

1. What: "Starting July 2026, Cohort and Activity metrics in My Dashboards are moving to upgraded data infrastructure"
2. Rollout: "July - August 2026 gradual rollout."
3. Action: "No action is required. The changes apply automatically."
4. Activity view types: "Retargeting data is available from February 2025." and "UA data is available from February 2026."
5. Lag: "Same-day data is not included for Retargeting and UA views. Data lags by 1 day."
6. Net metrics added: "Net Revenue / Net ROAS / Net ROI / Net ARPU / Net Profit", only for clients sending net revenue (`af_net_revenue` or ROI360 Store revenue).
7. CTV: "Cohort and Activity metrics are now available for CTV apps."
8. New dimensions: "Platform / Sub 1 / Engagement destination"
9. Cohort history: "data from May 6, 2024 onward" for most cohort metrics.
10. Unique Users daily history: "starts from June 3, 2025".
11. New unique user logic: "Users are now identified at the device level. A user who re-engaged multiple times is counted once"
12. Affected metrics: "In-app event Unique Users / Retention / Retention Rate / ARPU"
13. Approximation: "a probabilistic counting approach ... typically within 1-2%"
14. Activity totals: "Totals across a date range are available from June 3, 2025 onward." and "This is a permanent limitation."
15. Uninstalls: "The Uninstalls metric is temporarily unavailable."
16. Ad revenue time zone: "Ad revenue metrics across all dashboards now display in UTC, regardless of integration type or app-level timezone settings."
17. Change date for ad revenue: "On the change date (July 20th)" a lift may appear; "It's the same data shifted to a different day to align with UTC."
18. Fallback: "the Cohort & Retention dashboard remains available" for unique users before June 3, 2025 and for uninstalls.

### NOT STATED
- NOT STATED: the year next to "July 20th" (context is the July 2026 rollout); an end date for the uninstall outage.

### Changes / dated notes
- July to August 2026 rollout; July 20th ad revenue UTC change; history anchors May 6, 2024 and June 3, 2025.

---

## Bulletin: Aggregated LTV data availability
- Article id: 43193300429201
- URL: https://support.appsflyer.com/hc/en-us/articles/43193300429201
- UPDATED: 2026-12-09T14:47:54Z (EDITED 2026-01-27)

1. Change: "LTV aggregated data (including clicks,impressions and installs) will be retained for 25 months (2 years + 1 month) instead of 5 years"
2. Effective date: "April 1, 2026"
3. Action: "Export any required historical aggregated LTV data before April 1, 2026"
4. Surfaces affected: My Dashboards, Protect 360, SKAN Dashboard, Master API, Pivot Dashboard, Custom Dashboard, Overview Dashboard, Aggregated Pull API, Activity Dashboard, Events Dashboard, AppsFlyer MCP.
5. After the date: "aggregated LTV data older than 25 months is no longer accessible"
6. Symptom: "may return partial or empty results"
7. Side effect: "cohort and activity data may still be available, which can result in differences between datasets"

### NOT STATED
- NOT STATED: any change to raw data retention.

### Changes / dated notes
- Effective April 1, 2026 (bulletin edited 2026-01-27).
