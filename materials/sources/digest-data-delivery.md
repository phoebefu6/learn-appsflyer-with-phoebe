# Digest: data delivery (raw data, Data Locker, Pull API, Push API, Master API)

Source: local text copies of official AppsFlyer help articles in this folder, read 2026-12-10. Every fact below is backed by the quoted text. Quotes are verbatim except that long dashes in the source are written as hyphens (house rule), and table cells are joined with "/". "NOT STATED" means the article text in this folder does not say it. Short bulletins carry fewer than 12 facts because the source is that short.

---

## Raw data reporting overview
- Article id: 209680773
- URL: https://support.appsflyer.com/hc/en-us/articles/209680773
- UPDATED: 2026-12-09T14:12:38Z (EDITED 2026-08-11)

### What raw data is and how it is dated
1. Raw data is row-level event data: installs, in-app events, website visits, Protect360 blocked installs, ad revenue, postbacks. "Row-level data (aka raw data) describes events relating to users like installs, in-app events, website visits"
2. Three delivery routes are named at the top: download, API, Data Locker. "Raw data reports are available via download, API, and Data Locker."
3. Raw report date ranges are activity (event) dates, unlike aggregate reports. "The report date range relates to the activity (actual) date the event took place."
4. Aggregate reports are LTV-dated. "This is in contrast to aggregated reports where the date range is LTV-based."

### Tool comparison table (as written)
5. Raw data export page: UI download, CSV, single app, continuously updated, not scriptable, app-specific time zone and currency. "Raw data export page / Download report using the user interface / Format: CSV file"
6. Pull API: CSV, single app, scriptable, time zone selectable with default UTC, currency selectable with default USD. "Selectable Default: UTC" and "Selectable Default: USD"
7. Pull API is subject to quotas. "(*) Report generation quotas apply"
8. Data Locker: cloud bucket, no volume limits, CSV or Parquet, multi-app, UTC, USD. "Data streamed to a bucket in the cloud No volume limitations"
9. Data Locker availability window is 14 days. "Data availability window: 14 days."
10. Data Locker freshness: "Continuously updated with a lag of several hours"
11. Data Locker is marked premium: "Data Locker P" with the legend "(P) Premium feature"
12. Push API is marked premium ("Push API P"), real time, JSON or query params. "User journey data (installs, in-apps, retargeting, SKAN) sent to your servers in real-time."
13. Push API freshness: "Minutes after the event is recorded in AppsFlyer"
14. Push API carries both time zones and both currencies. "UTC + app-specific" and "USD + app-specific"
15. SDK conversion data: JSON, UTC, up to 8 seconds from first launch, least accurate. "in up to 8 seconds from the first app launch (up to 5 seconds on AppsFlyer servers"
16. Pull API data limit: "1M rows per call"
17. Data availability windows by tool: Pull API 90 days, Push API N/A, Data Locker 14 days, SDK lifetime. "90 days / N/A / 14 days / Lifetime (available in the SDK)"
18. Push API can lose data. "Yes, if receiving servers are down"
19. Push API needs server-side development and has high processing cost. "Server-side development / Optional / Required / Optional / Optional"
20. General retention rule: "In general, data is available for the previous 90 days."
21. Retention does not apply to aggregates. "Retention policies don't apply to aggregated data."

### Report types
22. Reports are grouped as User journey and Feature reports. "Feature: Relate to a given AppsFlyer feature but aren't part of the main user journey."
23. User journey report list (table): Clicks, Clicks from retargeting campaigns, Impressions, Impressions from retargeting campaigns, Installs, In-app events, Attributed ad revenue, Organic ad revenue, Retargeting ad revenue, Retargeting conversions (re-engagements and re-attributions), Retargeting in-app events, Retargeting sessions, Sessions, Non-organic uninstalls, Organic uninstalls, Cross-platform engagements. "Retargeting conversions (re-engagements and re-attributions)"
24. Unique to Data Locker: clicks, impressions (UA and retargeting), sessions (UA and retargeting), cross-platform engagements. Per-tool table: "Sessions / - / - / ✓ / - / -" (only the Data Locker column ticked).
25. Clicks and impressions exist only for non-SRNs. "Clicks and impressions data is made available by non-SRNs. SRNs don't make this data available."
26. Installs: Export data, Pull API, Data Locker, Push API and SDK conversion data all carry them. "Installs / ✓ / ✓ / ✓ / ✓ / ✓"
27. In-app events: Export data, Pull API, Data Locker, Push API (not SDK). "In-app events / ✓ / ✓ / ✓ / ✓ / -"
28. Uninstalls: Export data, Pull API, Data Locker only (not Push API). "Uninstalls / ✓ / ✓ / ✓ / - / -"
29. Retargeting conversions and retargeting in-app events: Export data, Pull API, Data Locker, Push API. "Conversions (re-attributions + re-engagements) / ✓ / ✓ / ✓ / ✓ / ✓"
30. Feature reports named: Ad revenue, Incrementality, SKAdNetwork, Postbacks, Protect360 fraud and validation rules. "Reports relating to additional features available in the platform"

### Field behaviour a teacher needs
31. Organic rows have empty attribution fields. "Organic: The media source field is either blank, null, or organic."
32. Three timestamps: "Attributed touch time: The time the user engaged with an ad." "Install time: The time that the app is launched for the first time." "Event time: The time the event takes place."
33. In install reports install time equals event time. "In install reports, the install and event times are the same."
34. Revenue comes from `af_revenue`. "The revenue and ROI data in AppsFlyer are derived from the af_revenue sent in events."
35. Use `af_price` (not `af_revenue`) for non-final revenue events such as add to cart. "for example, add_to_cart, use different parameters like af_price"
36. Event value is a JSON string. "The event value field contains all the data related to the event in a JSON."
37. Retargeting in-app events are double recorded. "Retargeting in-app events are doubly recorded in both the UA and retargeting in-app event raw data reports."
38. Sessions are not in the in-app events report; in raw data the session event is named `launch`. "In raw data, sessions have the event name launch."
39. In-app events exclude `af_app_opened`. "In-app events don't include the launch (af_app_opened) event."
40. Event geo is from the IP at event time. "Is derived using the user IP address at the time the event is performed."
41. Uninstall report is daily, and the event time is detection time. "the event time represents the time AppsFlyer determines the app was uninstalled, and not the actual uninstall itself"
42. Uninstall rows never carry the customer user id. "The CUID is never available."
43. AppsFlyer ID is per install per device and survives a device ID reset. "The ID persists if the user resets their device ID."
44. To build a journey: merge installs and in-app events and sort by "AppsFlyer ID, event time, and report type".
45. Postback reports exclude SRN installs, Meta/X/Apple Ads in-app events, organic users. "The report doesn't contain: SRN installs."
46. Postback reports are on Export Data and Pull API. "Postback reports (available via the Export Data page and Pull API)"
47. Postback HTTP 200 means received. "200: Confirms that the postback was received by the ad network"
48. Partners need advertiser permission for Protect360 reports. "Ad networks and agencies need advertiser permission to access Protect360 and Validation Rules reports"

### NOT STATED in this article
- NOT STATED: definitions of `event_revenue`, `event_revenue_usd`, `event_revenue_currency` (the article points to "the data field dictionary"; that dictionary is not in this digest). Only "Event name, event value, event revenue" are named as example fields.
- NOT STATED: the price or plan name behind "(P) Premium feature".
- NOT STATED: the numeric Pull API quota (only "Report generation quotas apply").
- NOT STATED: a per-report retention table; only the general 90 days and the per-tool windows.

### Changes / dated notes
- "Starting in March 2021, fields are populated according to a network's Advanced Privacy setting." (postback reports)
- File header: EDITED 2026-08-11, UPDATED 2026-12-09.

---

## Data Locker advertiser reports
- Article id: 4410643856657
- URL: https://support.appsflyer.com/hc/en-us/articles/4410643856657
- UPDATED: 2026-12-09T14:12:04Z (EDITED 2026-10-14)

1. Data Locker carries both aggregate and raw reports. "Aggregate and raw data reports available via Data Locker"
2. User journey raw data needs a Data Locker subscription. "User journey-raw data / Yes (2)" with note "(2) Except for Cross-platform engagements."
3. Protect360 raw reports need a Data Locker subscription. "Raw / Protect360 / Yes"
4. PBA and Incrementality raw reports do not need the subscription. "People-Based Attribution (PBA) / No"
5. SKAN raw and Cohort analytics do not need the subscription but need your own storage. "(1) If you don't have a Data Locker subscription, you must provide storage owned by you."
6. Revenue reports: "Ad revenue single version report requires a Data Locker subscription. All other reports require a ROI360 Advanced package subscription."
7. Advanced aggregated cohort: "(3) Available with Data Locker subscription or with analytics API suite."
8. Three freshness models: hourly, daily, versioned. "data is delivered using an hourly, daily, or versioned freshness model"
9. Hourly reports land in hourly `h` folders by arrival time. "written to hourly h folders based on when AppsFlyer receives the data"
10. Daily example is the uninstall report. "Reports that are generated once per day rather than updated continuously throughout the day."
11. Versioned reports republish a day; the latest version wins. "with the latest version being the most accurate"
12. Clicks, impressions, installs, in-app events, retargeting conversions, sessions, reinstalls: freshness "1-3 hours".
13. Ad revenue reports (attributed, organic, retargeting): freshness "Daily+1".
14. Uninstalls and Organic uninstalls: freshness "Daily-uninstall".
15. Reinstalls and Organic reinstalls are listed as their own category with "1-3 hours".
16. Cross-platform engagements: "Hourly", unique to Data Locker.
17. Protect360 reports in Data Locker: Blocked installs, Blocked in-app events, Blocked clicks (each "1-3 hours"), Post-attribution installs ("Daily").
18. Post-attribution installs lag one day. "the report for data generated on Monday is in the Tuesday report"
19. PBA is daily. "Daily available 10-12 hours after the end of the previous day UTC."
20. PBA and SKAN daily data land in the `h=23` folder and are ready by 12:00 UTC next day. "The data is available by 12:00 UTC on Tuesday"
21. PBA report types: "Website visits / Website events / Website-assisted installs / Conversion Paths"
22. PBA ignores the app filter. "Data segregation by app isn't available."
23. SKAN report types: "Postbacks / Postbacks copy (sent directly by iOS to AppsFlyer) / Installs / Redownloads / In-app events"
24. Cohort analytics aggregated reports: "Cohort unified / Cohort user acquisition / Cohort retargeting", typically "available by 12:00 UTC in the folder of the preceding day".
25. Advanced raw data reports are labelled Beta here. "Advanced raw data reports (Beta)"
26. Advanced Reports cover the journey with three reports. "from the first engagement to conversion and post-install activity, using just three reports"
27. The three: Raw engagements, Conversions, End-user events, each "1-3 hours" and unique to Data Locker.
28. Advanced Conversions report excludes reinstalls. "Reinstalls are not included in this report."
29. For CTV, PC and console, retargeting conversions and retargeting end-user events are excluded. "retargeting conversion events are not included"

### NOT STATED in this article
- NOT STATED: the full folder/partition path (only "hourly h folders" and "h=23 folder"; the article links to a separate "Folder structure" page not in this folder set).
- NOT STATED: file format (CSV/Parquet is stated in the Raw data overview, not here), time zone, currency, or the 14-day window.
- NOT STATED: price of the Data Locker subscription.

### Changes / dated notes
- No dated notices in the body. File header: EDITED 2026-10-14, UPDATED 2026-12-09.

---

## Data Locker - cloud service setup
- Article id: 360017603577
- URL: https://support.appsflyer.com/hc/en-us/articles/360017603577
- UPDATED: 2026-12-09T14:12:13Z (EDITED 2026-07-31)

1. Destinations named in the summary: "GCS, AWS, BigQuery, or Snowflake."
2. The body also documents Azure and a beta Yandex option. "Choose Azure Blob." and "[Beta] Yandex Cloud storage"
3. Storage is customer-owned. "stream data to your selected and owned storage solution, whether it is a bucket or a data warehouse"
4. Do not delete files early. "You can delete files from Data Locker 25 or more hours after they were written."
5. GCS bucket must be exclusive. "Exclusive means no other service writes data to the bucket."
6. GCS suggested bucket name: `af-datalocker`. "Suggested bucket name: af-datalocker."
7. GCS principal: `af-data-delivery@af-raw-data.iam.gserviceaccount.com`, role "Cloud storage > Storage Object Admin".
8. AWS bucket name prefix is mandatory. "The prefix af-datalocker- is mandatory. The suffix is free text."
9. AWS bucket policy grants four actions: `s3:GetObject`, `s3:ListBucket`, `s3:DeleteObject`, `s3:PutObject`.
10. AWS principal ARN in the policy: `arn:aws:iam::195229424603:user/product=datalocker__envtype=prod__ns=default`.
11. KMS-encrypted buckets are optional and need `kms:GenerateDataKey*`. "[Optional] Add support for KMS-encrypted buckets."
12. 14 AWS regions are supported, for example `ap-southeast-1` and `us-east-1`. "Asia Pacific (Singapore): ap-southeast-1"
13. Azure needs hierarchical namespace. "Under the Security tab, select Enable Hierarchical namespace."
14. Azure connection is created in AppsFlyer under "Data Locker > New connection" using storage account name and key.
15. Yandex must be enabled by a CSM. "Contact your AppsFlyer CSM to enable Yandex in Data Locker."
16. BigQuery principal: `datalocker-bq-admin-prod@datalocker-bq-prod.iam.gserviceaccount.com` with role "BigQuery Data Editor".
17. BigQuery needs billing. "Without a billing account, Data Locker cannot create or write to tables in the BigQuery destination"
18. Snowflake is additive to the bucket. "data is sent to Snowflake and continues to be available in your selected cloud storage"
19. Snowflake freshness and schema equal the bucket. "The data freshness rate is the same as that of the data provided in a bucket."
20. Snowflake `_ingestion_time` is not UTC. "the _ingestion_time column is populated in the system's local timezone (not UTC)"
21. Dedup rule: "ingest only those rows where _ingestion_time > max_ingestion_time"
22. Snowflake share is time limited. "data in the shared database is only available for a limited period (currently 14 days)"
23. Snowflake share name pattern example: `APPSFLYER_ACC_XXX_DATA_LOCKER`.
24. Reports are always compressed. "Reports cannot be stored uncompressed"
25. Changing the BigQuery dataset location requires re-saving the connection. "you need to re-save your connection in AppsFlyer"
26. Snowflake on GCP has limited support. "Limited support. Contact AppsFlyer support to verify availability for your region."

### NOT STATED in this article
- NOT STATED: cadence, folder structure, file format, time zone of timestamps, whether Data Locker is premium.
- NOT STATED: any limit on the number of connections.

### Changes / dated notes
- Yandex Cloud storage is tagged "[Beta]". No dated notices. File header: EDITED 2026-07-31, UPDATED 2026-12-09.

---

## About Data Locker Advanced Reports
- Article id: 45424430660497
- URL: https://support.appsflyer.com/hc/en-us/articles/45424430660497
- UPDATED: 2026-11-10T19:04:53Z (EDITED 2026-09-03)

1. What they are: "consolidated, typed, and consistently named event-level data across mobile, web, and connected TV (CTV) platforms"
2. Organised by data product. "Advanced Reports organize event-level raw data around data products."
3. One file, shared schema across platforms. "Data from mobile, web, and CTV lives in a single file with a shared schema."
4. Legacy reports are all strings. "Legacy reports returned all fields as plain strings with inconsistent naming"
5. Typed fields: "integers, booleans, timestamps, and enums, instead of plain strings"
6. Schema customisation: "add or remove fields to match your downstream requirements"
7. Report-level filters: "scope data to a specific platform, conversion type, country, or event"
8. Pre-built templates exist. "start instantly with field and filter configurations designed for common use cases"
9. Legacy structure is "Fragmented across multiple reports"; Advanced is "Consolidated, one report covers the full data product".
10. Engagements report: mobile clicks and impressions, UA and retargeting; "Platforms: Mobile"; "Data freshness: 1-3 hours".
11. Conversions report: all installs organic and non-organic; "Platforms: Mobile, Web, CTV"; "Data freshness: 1-3 hours".
12. End-user events report: "sessions, purchases, registrations, and level completions"; Mobile, Web, CTV; 1-3 hours.
13. End user events cross-platform report extends End-user events. "to support cross-platform use cases"
14. Conversions cross-platform report shows the assisting chain; "Data freshness: 4 hours".
15. Templates available: "Web Conversions" (Conversions) and "Web Events" (End-user events).
16. A saved template report is independent. "Changes to the template do not affect reports that have already been saved from it."
17. Conversions filters: "Conversion type, Country, Platform group, Platform, Media source, and App"
18. Engagements filters: "Campaign type, Engagement type, Country, Media source, and App"
19. End-user events filters: "Event name, Platform group, Conversion type, Country, Is primary attribution, Media source, and App"
20. More filters are promised. "Additional filters will follow over time."

### NOT STATED in this article
- NOT STATED: the word Beta (the Data Locker advertiser reports article labels them "(Beta)"), pricing or plan, file format, time zone, retention window, field names.

### Changes / dated notes
- No dated notices. File header: EDITED 2026-09-03, UPDATED 2026-11-10.

---

## Pull API raw data
- Article id: 360007530258
- URL: https://support.appsflyer.com/hc/en-us/articles/360007530258
- UPDATED: 2026-12-09T14:11:50Z (EDITED 2026-03-12)

1. Output is CSV. "Use this API to get raw data reports in CSV files."
2. Filters: "Media source, date range, in-app event name, and geo."
3. Extra capabilities: "Select currency" and "Select timezone".
4. Non-organic reports and refresh: Installs (Real-time), In-app events (Real-time), Uninstalls (Daily), Reinstalls (Real-time).
5. Organic reports: Organic Installs (Continuous), Organic in-app events (Continuous), Organic uninstalls (Daily), Organic reinstalls (Daily).
6. Retargeting reports: Conversions (Real-time), In-app events (Real-time).
7. Ad revenue raw data: Attributed ad revenue (Daily), Organic ad revenue (Daily).
8. Protect360 fraud reports: Installs (Real-time), Post-attribution installs (Daily), In-app events (Real-time), Post-attribution in-app events (Daily), Clicks (Real-time), Blocked install postbacks (Real-time).
9. Postback reports: Install postbacks (Daily), In-app event postbacks (Daily), Retargeting in-app event postbacks (Real-time), Retargeting conversions postbacks (Real-time).
10. Auth: token in a header, retrieved by an admin, type V2.0. "API token type required / V2.0 token" and "the API token to be used in the authentication header"
11. `from` / `to` relate to activity date; formats "yyyy-mm-dd, yyyy-mm-dd hh:mm, or yyyy-mm-dd hh:mm:ss".
12. The space must be URL-encoded. "from=2020-04-01%2001:00:00"
13. `media_source` needs `category`: "For Meta ads, set category and media source to facebook"; "For X Ads, set category and media source to twitter"; others "set category to standard".
14. `maximum_rows` default is 200K. "[Default] if no value is sent, up to 200K rows"
15. `maximum_rows=1000000` gives up to 1M rows. "1000000: Up to 1M rows return"
16. A report of exactly the cap means truncation. "If a report has exactly 200K/1M rows, then assume rows are missing."
17. `event_name` takes a comma list. "event_name=af_purchase,ftd"
18. `reattr` default false returns UA; true returns retargeting. "If true, retargeting attribution data returns."
19. `additional_fields` adds non-default fields. "additional_fields=device_download_time,deeplink_url"
20. Why additional fields are opt-in: "so that new fields don't impact your existing import and ingestion processes"
21. `currency` default USD. "If the parameter is not sent, data returns as USD."
22. `currency=preferred` returns app-specific currency. "the currency set in the app settings"
23. `timezone` default UTC. "[Default] Data returns using UTC."
24. `timezone` takes a numeric offset, encoded. "+10:00 encodes to %2B10%3A00"
25. `geo` accepts one country per call. "You can set only one country code filter per API call."
26. Install-time filter parameters are written as `from_install time` and `to_install_time` (spelled exactly so in the article), format yyyy-mm-dd.
27. Install date range rule: "Install date range must be earlier than the activity date range."
28. `agency` filters to an agency; with non-transparent agencies media source filters are ignored. "the media source filters don't apply for non-transparent agencies"
29. Time splitting: `to` with a time is exclusive. "Date and time = up to, but not including, the shown time"
30. Worked example: "An app owner has 1300K daily installs" and splits the day "into two 12-hour URI calls".
31. Default fields include `Event Revenue`, `Event Revenue Currency`, `Event Revenue USD`, `Cost Model`, `Cost Value`, `Cost Currency`, `AppsFlyer ID`, `Customer User ID`, `Is Primary Attribution`, three contributor blocks (display names as listed).
32. Access: "Ad network access / No", "Agency access / Yes".
33. Freshness: "Equivalent to the availability of the data in the overview dashboard." with daily exceptions "Uninstalls / Post-attribution in-app events / Ad revenue".
34. Historical data: "Yes. According to retention and rate limitation policies."
35. Troubleshooting a raw vs aggregate mismatch: "Verify that you have set the timezoneparameter. If you don't, data is sent using UTC"

### NOT STATED in this article
- NOT STATED: the URL shape / host / path (the article says "follow their Pull API raw data instructions in the developer hub").
- NOT STATED: calls-per-day or per-minute numbers (only a link: "API limitations for raw data.").
- NOT STATED: the 90-day window (that is in the Raw data overview), and what each of `Event Revenue`, `Event Revenue Currency`, `Event Revenue USD` holds.
- NOT STATED: whether Pull API raw data is premium.

### Changes / dated notes
- No dated notices. File header: EDITED 2026-03-12, UPDATED 2026-12-09.

---

## Pull API aggregate data
- Article id: 207034346
- URL: https://support.appsflyer.com/hc/en-us/articles/207034346
- UPDATED: 2026-12-09T14:11:46Z (EDITED 2026-03-18)

1. Output is CSV aggregate reports for UA and retargeting. "get aggregate data reports for user acquisition (UA) and retargeting in CSV files"
2. Freshness matches Export Data and Overview. "Data freshness rates are the same as the equivalent report on the Export Data page"
3. Cost can lag. "cost can update with a delay of several hours, depending on the partner providing the cost data"
4. Filters: "Media source and date range."
5. Report list: "Partners (media source)", "Partners by date", "Daily", "Geo", "Geo by date report", each for UA and retargeting.
6. Retargeting needs a flag. "For retargeting reports, add the &reattr=true to the URI."
7. Auth is the same V2.0 token in a header. "API token type required / V2.0 token"
8. `from` / `to` are LTV dates. "The range is the LTV (install) date range."
9. Date format yyyy-mm-dd only. "Format: yyyy-mm-dd,"
10. `attribution_touch_type=impression` returns view-through KPIs. "to get view-through attribution (VTA) KPIs"
11. Some VTA KPIs show N/A. "don't have values associated with them and display the value N/A instead"
12. Currency is fixed. "Aggregate Pull API reports always use the app-specific currency."
13. `timezone` default UTC. "If the parameter is not sent, data returns using UTC."
14. `timezone` uses Joda-Time names, for example `timezone=Europe%2fParis`. "The Joda-Time value must be identical to the value in the app settings page."
15. Joda-Time handles DST. "Joda-Time time zone format takes into account daylight saving time."
16. Time zone only applies after the setting date. "Any data prior to the date of the change uses UTC as the timezone."
17. Template URIs pre-fill the app time zone. "Template URIs are populated with the timezone parameter set to the app-specific time zone."
18. Cost scope: "Cost data is for UA campaigns only; not for retargeting or inactive campaigns (campaigns without any installs)."
19. History: "Aggregated LTV data is available for up to 25 months (2 years + 1 month)"
20. Row cap: "API calls return a max. of 200K rows."
21. Aggregation source cap: "Pull API for aggregated data can aggregate up to 1M rows of raw data."
22. Truncation rule: "If a report has exactly 200K rows, then assume rows are missing."
23. Campaign renames: "Pull API reports don't support campaign name changes"
24. Access: ad network N, agency Y, organic Y, non-organic Y.

### NOT STATED in this article
- NOT STATED: the URL shape, calls-per-day limits (row "Rate limitations / Limitation" is a link only), `maximum_rows` for aggregate, premium status.

### Changes / dated notes
- No dated notices in the body (the 25-month figure matches bulletin 43193300429201, effective April 1, 2026). File header: EDITED 2026-03-18, UPDATED 2026-12-09.

---

## Push API streaming raw data
- Article id: 207034356
- URL: https://support.appsflyer.com/hc/en-us/articles/207034356
- UPDATED: 2026-10-14T10:40:50Z (EDITED 2026-08-13)

1. What it does: "Push API streams raw data generated by AppsFlyer attribution and SKAdNetwork (SKAN) attribution as messages to your servers."
2. Trigger and timing: "Messages are sent soon after the event is recorded on the AppsFlyer platform. This is typically within minutes."
3. Endpoint limits: "AppsFlyer: 6 endpoints" and "SKAdNetwork: 3 endpoints" per app.
4. Message type is identified by `event_name`, `conversion_type`, `campaign_type` (and `event_type`).
5. Example of an organic install message: "conversion_type=install campaign_type=organic event_name=install"
6. Message types (AppsFlyer attribution): Install, Install in-app events, Re-engagement, Re-engagement in-app events, Re-attribution, Reinstall, Re-attribution in-app events.
7. `event_type` values include `install`, `organic-install`, `install-in-app-event`, `organic-install-in-app-event`, `re-engagement-in-app-event`, `re-attribution`, `reinstall`, `organic-reinstall`, `re-attribution-in-app-event`.
8. Format: key:value, JSON example; method POST or GET. "Messages have a key:value structure." and "Select an HTTP method: POST or GET"
9. Empty keys are omitted. "Blank or null keys aren't sent at all."
10. UTC timestamp format: "yyyy-mm-dd hh:mm:ss.sss", example "2019-09-17 00:09:00.123".
11. App time zone timestamp format: "yyyy-mm-dd hh:mm:ss.sss±th:tm", example "2019-09-17 18:00:16.000+0900".
12. Unique fields: `selected_currency`, `revenue_in_selected_currency`, `cost_in_selected_currency`, `install_time_selected_timezone`, `event_time_selected_timezone`, `attributed_touch_time_selected_timezone`, `device_download_time_selected_timezone`, `selected_timezone`.
13. Those reflect the setting at send time. "This is the app-level setting in force at the time the API message is sent."
14. Your endpoint must answer 200. "your endpoint must return an HTTP 200 status code"
15. Timeout: "A timeout mechanism, having a 4-second duration, is used." (the test-message section says "2-second duration").
16. Ports and TLS: "Ports: 80, 443"; "TLS 1.1 / TLS 1.2+".
17. Mandatory fields: "App ID, Event name, Event time, IDFA (iOS) or Advertising ID (Android)"
18. In-app event selection cap: "Select one or more (up to 52 events) or All in-app events."
19. An event must exist before it can be selected. "You can only select an in-app event after it has been recorded at least once."
20. "Selecting all does not automatically include message fields that are added in the future."
21. SKAN messages go to one endpoint and are typed by `event_type`: `skad-install`, `skad-re-download`, `skad-in-app-event`, `skad-postback`, `skad-postback-copy`.
22. SKAN timing: "Processed daily" and "Expect to receive event messages 08:00-11:00 UTC (exact times fluctuate)".
23. Do not forward AppsFlyer-attributed data to third parties. "You can breach privacy regulations, like CCPA"
24. Authentication token: a customisable authorization header per app ID. "defining the token name and value associated with each app ID"
25. Custom headers are not supported. "The Push API supports using the Authorization header for authentication tokens only."
26. Test messages lack the token. "Test message headers do not include the authentication token."
27. Duplicate retargeting in-app events appear if both Install in-app events and Retargeting in-app events are enabled. "This is done to attribute revenue to both the UA media source and the retargeting media source."
28. No history. "Historical data / Not supported. If you are missing data, use Pull API to get the data."
29. Ad networks and agencies: "Not available".
30. Who can change settings is stated two ways: "All team members with permissions to access the API can make changes" and, in the limits table, "Only the AppsFlyer account owner can make changes to Push API settings." (teach as: check current permissions).

### NOT STATED in this article
- NOT STATED: that Push API is premium (the Raw data overview marks it "Push API P"; this article does not).
- NOT STATED: retry policy after a failed send, message ordering guarantees, messages-per-second limits.
- NOT STATED: uninstall messages (no uninstall type is listed; the overview table shows Push API does not carry uninstalls).

### Changes / dated notes
- No dated notices. File header: EDITED 2026-08-13, UPDATED 2026-10-14.

---

## Master API - user acquisition metrics via API
- Article id: 213223166
- URL: https://support.appsflyer.com/hc/en-us/articles/213223166
- UPDATED: 2026-11-26T18:53:20Z (EDITED 2026-03-18)

1. What it returns: "selected LTV, activity, retention, cohort, and Protect360 campaign performance KPIs by API, in CSV or JSON format"
2. Multi-app. "Select 1 or more apps."
3. Freshness: "Is calculated daily. The updated data is available to you within 24-48 hours, depending on your app-specific timezone."
4. It powers Pivot. "Is the infrastructure upon which the AppsFlyer pivot table is built."
5. Mandatory parameters: `app_id`, `from`, `to`, groupings, KPIs.
6. `app_id`: "Prefix iOS apps with id" and "Use all app IDs to query for all your apps".
7. Date range is LTV attribution date, 1-31 days. "Number of the days in the range: 1-31 days"
8. Groupings syntax: "groupings=pid,geo"
9. KPIs syntax: "kpis=installs,clicks, impressions,sessions,retention_day_7"
10. Grouping API names: `app_id`, `pid` (media source), `af_prt` (agency), `c` (campaign), `af_adset`, `af_ad`, `af_channel`, `af_siteid`, `af_keywords`, `is_primary`, `af_c_id`, `af_adset_id`, `af_ad_id`, `install_time`, `attributed_touch_type`, `geo`.
11. For Activity KPIs install time means event time. "In the context of Activity KPIs, regard install time as event time."
12. LTV KPI names: `impressions`, `clicks`, `installs`, `cr`, `sessions`, `loyal_users`, `loyal_users_rate`, `cost`, `revenue`, `roi`, `arpu_ltv`, `average_ecpi`, `uninstalls`, `uninstalls_rate`, `event_counter_[event_name]`, `unique_users_[event_name]`, `sales_in_usd_[event_name]`.
13. LTV definition used here: "Lifetime Value - Aggregate Events segmented by install day up and until today"
14. `loyal_users_rate` is "Loyal users/installs".
15. `average_ecpi` needs both inputs. "Available only if cost and installs are included in the call."
16. Retention KPIs: `retention_day_[x]`, `retention_rate_day_[x]`; "The maximum retention day number is 30 days post-install, where day 0 is the install day."
17. Early retention request returns the previous cohort. "the metric that returns relates to users who installed on Dec 31"
18. Activity KPIs: `activity_average_dau`, `activity_average_mau`, `activity_average_dau_mau_rate`, `activity_average_arpdau`, `activity_sessions`, `activity_revenue`, `activity_event_counter_[event_name]`, `activity_sales_in_usd_[event_name]`, `activity_average_unique_users_[event_name]`.
19. MAU definition here: "one MAU day represents the unique users in the preceding 30 days"
20. Activity is unified. "Activity KPIs include unified data (UA and retargeting together)."
21. Cohort KPIs: `cohort_day_[x]_total_revenue_per_user`, `cohort_day_[x]_revenue_per_user`, `cohort_day_[x]_total_sessions_per_user`, `cohort_day_[x]_sessions_per_user`, `cohort_[x]_days_total_revenue_per_user`, and event variants.
22. Cohort day range: "The cohort day value [x] must be in the range of 1-90." Day 0 is not supported in Master API.
23. Rounding: "Cohort per user KPIs are calculated using four decimal places." Example: "9/100000=0.00009" shows as 0.
24. Protect360 KPIs include `blocked_installs`, `blocked_installs_rate`, `post_attribution_installs`, `total_fraudulent_installs`, `real_time_fake_installs`, `real_time_hijacked_installs`, `blocked_installs_click_flood`, `blocked_installs_ctit_anomalies`, `blocked_installs_bots`, `click_flood_over_1_hour_rate`, `click_flood_over_5_hours_rate`, `install_fraud_new_devices_total`, `install_fraud_lat_devices_total`.
25. Calculated KPIs: keys start with `calculated_kpi_`; "addition (+) encoded as %2b ... division (/) encoded as %2f".
26. Calculated KPI example (cohort day 7 ROI): "(cohort_day_7_total_revenue_per_user-average_ecpi)%2Faverage_ecpi"
27. Filters: `pid`, `c`, `af_prt`, `af_channel`, `af_siteid`, `geo`, comma lists. "pid=organic,applovin_int"
28. Defaults: "USD for currency and UTC for timezone".
29. `currency=preferred` and `timezone=preferred` switch to app settings, only if all apps match. "supported only if all apps have the same timezone/currency. Otherwise, UTC and USD are used."
30. Format: CSV default, `format=json` optional.
31. Row cap: "Maximum rows per report / 200K"
32. History: "LTV data: 25 months (2 years + 1 month) / Cohort data (daily cohort): 2 years / Activity data: 3 years"
33. Not for partners: "Agencies / Master API not available" and "Ad networks / Master API not available".
34. Retargeting: "Not supported." except Activity KPIs "from after February 1, 2025 include unified data".
35. Cost gap: campaigns with cost but no installs "in the recent past (approx. 7 days), are not available via Master API".
36. Unsupported grouping returns N/A. "requesting retention_rate_day_7 grouped by af_channel returns N/A"
37. Event names with "/" are not supported. "avoid the user of / in event names"
38. May differ from Cohort API/dashboard. "Results may differ due to different handling of reinstalls and timing issues."

### NOT STATED in this article
- NOT STATED: the URL shape, token type, calls-per-day limits, and whether Master API is premium/paid.
- NOT STATED: formulas for `cr`, `roi`, `uninstalls_rate` (only names: "Conversion Rate", "Return on Investment over a certain time frame", "Uninstallation rate").

### Changes / dated notes
- "Activity KPIs for traffic from after February 1, 2025 include unified data (UA and retargeting together)."
- See bulletin 49896622875537 below (October 15, 2026).
- File header: EDITED 2026-03-18, UPDATED 2026-11-26.

---

## Bulletin: Activity data update in Master API and Pivot
- Article id: 49896622875537
- URL: https://support.appsflyer.com/hc/en-us/articles/49896622875537
- UPDATED: 2026-12-09T14:47:35Z (EDITED 2026-09-17)

1. What changes: "Master API and Pivot are moving to use the same Activity data that already powers My Dashboards"
2. Goal: "so Activity metrics match everywhere you look"
3. Effective date: "October 15, 2026"
4. Affected KPIs: `activity_average_dau`, `activity_average_dau_mau_rate`, `activity_average_arpdau`, `activity_sessions`, `activity_revenue`, `activity_event_counter_[event_name]`, `activity_sales_in_usd_[event_name]`, `activity_average_unique_users_[event_name]`.
5. Not affected: "activity_average_mau isn't affected."
6. Other data types unchanged. "Cohort, LTV, Retention, and other data types aren't changing."
7. Mixed reports may mismatch. "some values, especially media source / pid, may not match until those data types adopt the same changes"
8. Expected variance: "For Unique Users, DAU, and related metrics, expect up to a 3% difference."
9. Touch type rollup: "Pre-install" and "preload" now roll up into "download" for the `attributed_touch_type` grouping.
10. Nulls: "Nulls are replaced with empty strings." including organic/None media source.
11. Renames: "facebook becomes Facebook Ads, and twitter and twitter_int become Twitter."
12. Truncation limits: `ad_id` (250), `ad_name` (256), `event_name` (100), `app_version` (64), `agency` (32), `keywords` (90), `install_app_store` (50), `os_version` (20).
13. Action: "most customers don't need to take any action"; review filters "after October 15, 2026. Old values may return different or no results."

### NOT STATED in this bulletin
- NOT STATED: whether history is restated, and any change to time zone, currency or row limits.

### Changes / dated notes
- Effective October 15, 2026 (bulletin edited 2026-09-17).
