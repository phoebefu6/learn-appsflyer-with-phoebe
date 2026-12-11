# Digest: discrepancies and fraud (app stores, Google Analytics, Meta ads, Google Ads, Protect360, Enhanced attribution, CTIT)

Source: local text copies of official AppsFlyer pages in this folder, read 2026-12-10. Every fact below is backed by the quoted text. Quotes are verbatim except that long dashes in the source are written as hyphens (house rule), and table cells are joined with "/". "NOT STATED" means the page text in this folder does not say it. Short pages carry fewer than 12 facts because the source is that short.

---

## Resolve AppsFlyer App stores discrepancies
- Article id: 207040726
- URL: https://support.appsflyer.com/hc/en-us/articles/207040726
- UPDATED: 2026-11-03T07:39:39Z (EDITED 2025-04-05)

1. Both directions happen. "in some instances, the app store records more installs than AppsFlyer. In other instances, AppsFlyer records more"
2. Non-organic counts stay accurate. "the AppsFlyer attribution model credits one install per ad click"
3. Even across a user's devices. "even for a specific user with more than one device registered in the app store"
4. Re-attribution window default: "by default 3 months"
5. Re-attribution window range: "You can set the re-attribution window from 1 to 24 months."
6. Launch rate benchmark: "About 90% of mobile app downloads result in at least one launch"
7. That benchmark varies. "this can vary significantly in different geos and verticals"

### Table as written: why AppsFlyer attributes less

| Cause | App stores | AppsFlyer | AppsFlyer tip |
|---|---|---|---|
| Install definitions | "App stores record installs after the user downloads and installs the app, whether the user later launches the app or not." | "AppsFlyer records new installs only after the first launch." | "About 90% of mobile app downloads result in at least one launch" |
| Install record date | "App stores record the date of the download as the day of install." | "AppsFlyer records the date of the first launch as the day of install." | "use longer periods of time as your queried date range to minimize this discrepancy" |
| Time zones | "Data displays according to the local time zone of the advertiser." | "By default, data displays using UTC±00:00 time zone." | "You can set the app-preferred time zone to reduce this discrepancy" |
| Android user uninstalls and re-installs within the defined re-attribution window | "In some views, Google Play shows two unique installs for the same user" | "the user is not considered as new in AppsFlyer when re-installing" | "You can set the re-attribution window from 1 to 24 months." |
| iOS user uninstalls and re-installs inside the defined re-attribution window | "iTunes counts a new install every time the user uninstalls and re-installs." | "the user is not considered as new in AppsFlyer when re-installing" | "You can set the re-attribution window from 1 to 24 months." |

### Table as written: why AppsFlyer attributes more

| Cause | App stores | AppsFlyer | AppsFlyer tip |
|---|---|---|---|
| Upgrading an existing app install from a version without the AppsFlyer SDK to one with it | "The app stores regard this as the same user; not as a new install." | "AppsFlyer shows the upgrade as organic installs." | "This peak usually drops after a few days as most users finish upgrading the app." |
| Device ID reset and Limit Ad Tracking Fraud | "App stores regard this as the same user; not as a new install." | "AppsFlyer sees it as a new install on a new device." | "Protect360 anti-fraud solution detects if your app is suffering from these types of fraud" |
| Installs coming from out of store markets and pre-installs | "Google Play does not record these installs." | "AppsFlyer counts these installs." | "consult the documentation for the correct setup" |
| Android user uninstalls and re-installs after the re-attribution window expires | "In some views, Google Play shows unique users" | "the re-install is considered as a new regular install in AppsFlyer. This means the same user is counted twice." | "You can set the re-attribution window from 1 to 24 months." |

8. Total causes documented: 5 under-attribution rows and 4 over-attribution rows (9 in all).
9. Migration tip for new accounts: "New accounts may wish to migrate their existing users to AppsFlyer to prevent this peak"

### NOT STATED in this article
- NOT STATED: an acceptable discrepancy percentage; the iOS after-window reinstall case (only Android has an "after the window expires" row); which Google Play or App Store Connect report to compare against.

### Changes / dated notes
- None. File header: EDITED 2025-04-05, UPDATED 2026-11-03.

---

## Google Analytics integration - Discrepancies
- Article id: 4413026674833
- URL: https://support.appsflyer.com/hc/en-us/articles/4413026674833
- UPDATED: 2026-10-28T09:04:22Z (EDITED 2026-08-09)

Six causes are documented; each is listed with its supporting text.

1. Cause 1, non-consenting iOS users: "When AAP is enabled for your app, AppsFlyer doesn't send postbacks to Google Analytics for non-consenting iOS 14.5+ users."
2. Effect: "In case your app has a large number of such users, there will be a discrepancy"
3. Cause 2, Customer user ID: "Google Analytics associates events by Customer User ID."
4. Default ID sent: "The Customer User ID that AppsFlyer sends by default is GAID or IDFA."
5. Reinstallers are one user in GA. "Google Analytics sees re-installing users ... as the same users."
6. In GA the same user carries: "regular-install / regular-in-app-event / reattribution-install / reattribution-in-app-event".
7. AppsFlyer sees two users: "A user that comes from a UA campaign" and "A user that comes from a retargeting campaign".
8. Dual SDKs: "discrepancies might arise if you implement both GA and AppsFlyer SDK"
9. Cause 3, time zone: "If the time zone of your GA dashboard differs from that of your app's timezone in AppsFlyer, data might not align."
10. Worked example: "Your app's dashboard is configured to GMT +13 and your GA dashboard is configured to GMT."
11. Result of the example: "data that appears in GA dashboard for March 2nd only appears in your app's dashboard if you choose March 3rd"
12. Cause 4, duplicate events: "AppsFlyer's event deduplication mechanism is different than the one that Google Analytics uses."
13. Cause 5, session count: "AppsFlyer counts sessions each time the app is launched or comes back to the foreground."
14. GA sessions: "Google Analytics counts sessions according to CID (customer user id) and activity."
15. Worked example: a user backgrounds and reopens 4 more times "in an interval of about 5 minutes"; "To AppsFlyer, this counts as 5 different sessions. However, to Google Analytics this counts as a single session."
16. Cause 6, views and filters: "make sure you view data in the All Web Site Data view in Google Analytics"

### NOT STATED in this article
- NOT STATED: GA4 vs Universal Analytics distinction, the GA session timeout value, the AppsFlyer dedup window, any expected discrepancy percentage.

### Changes / dated notes
- None. File header: EDITED 2026-08-09, UPDATED 2026-10-28.

---

## Meta ads discrepancies
- Article id: 4410481130641
- URL: https://support.appsflyer.com/hc/en-us/articles/4410481130641
- UPDATED: 2026-12-09T14:36:37Z (EDITED 2025-11-17)

### Attribution model differences (table)
1. Click lookback, Meta: "7 days (Note that there are some specific cases where the default is different)."
2. Click lookback, AppsFlyer: "1-30 days. Make sure to set to 7 days with Meta ads."
3. View-through lookback, Meta: "1 day".
4. View-through lookback, AppsFlyer: "1 day by default, but can be configured to be 1-48 hours (keep this default value)"
5. Multi-channel: "Meta ads self-attributes installs regardless of other media sources." vs "AppsFlyer uses last-click attribution".
6. Cross-device: Meta "attributes its users that click and install on different devices"; "AppsFlyer attributes single devices, which perform both the engagement and the install".
7. Time zone, Meta: "Meta ads default reporting time zone is PST."
8. Time zone, AppsFlyer: "AppsFlyer's default app time zone is UTC+0."
9. Install referrers: installs without an advertiser ID attributed via Google Play, Facebook or Instagram install referrer are not reported back. "it will appear in AppsFlyer but not in Meta ads"
10. Worked example on windows: AppsFlyer window set to 1 day vs Meta 7 days; users who launch "after 2-7 days are attributed as organic users on AppsFlyer, while Meta ads self-reports these users".

### In-app event differences (table)
11. Lifetime definition: "A user's lifetime on Meta ads is defined as up to 7 days" vs "In AppsFlyer, a Meta ads user's lifetime is defined as up to 180 days."
12. Unmapped events: "they are not mapped to Meta ads, and therefore aren't sent"
13. Unsent revenue: "Make sure the Send Revenue boxes of the in-app events are always checked"
14. Missing event values: sent only "if they have the correct structures".
15. Different event count: "The Facebook (FB) dashboard is activity-based, while the AppsFlyer (AF) Overview and Event dashboards are LTV-based."

### Other causes
16. How to detect: "Compare events listed in Meta ads Event Manager to those in AppsFlyer reports."
17. Re-engagement campaigns, new users: recorded "as new user acquisition installs on AppsFlyer, which belong to a re-engagement campaigns on Meta ads".
18. Re-engagement campaigns, within window: "considered as re-attributions and appear on the retargeting page of AppsFlyer, while they may be appearing as new installs by Meta ads".
19. Cross-device example: Android click, iPad install; Meta "answers with the campaign 'Android Females'".
20. Validation rules: "Meta ads self-reports installs to itself, while AppsFlyer rejects the same installs."
21. Protect360: "there may be installs since Meta ads self-reports, while AppsFlyer rejects"
22. Validation example: rule accepts "users from Canada and the US only"; a user from Spain is self-reported by Meta and rejected by AppsFlyer.
23. Dual SDK: "Meta ads doesn't de-duplicate in-app events that are reported from both SDKs."
24. Fix: "Don't configure events in the Facebook SDK." or "Disable the Meta ads in-app events mapping from AppsFlyer."
25. AEM on iOS: "install counts shown in Meta Ads Manager and AppsFlyer can vary-sometimes higher, sometimes lower"
26. AEM direction 1: "Meta may record conversions internally but choose not to send corresponding AEM claims to AppsFlyer."
27. AEM direction 2: "Meta may send AppsFlyer an AEM claim for a modeled conversion that doesn't appear in Ads Manager."

### NOT STATED in this article
- NOT STATED: an expected discrepancy percentage; SKAN-specific causes; the "specific cases where the default is different".
- Note for teachers: the troubleshooting article (115005600889) says "Meta Ads offers partial LTV data, limited to 28 days following the install", while this article says lifetime "up to 7 days". The two sources differ.

### Changes / dated notes
- None. File header: EDITED 2025-11-17, UPDATED 2026-12-09.

---

## Google Ads (AdWords) - FAQ and discrepancies
- Article id: 4417303339921
- URL: https://support.appsflyer.com/hc/en-us/articles/4417303339921
- UPDATED: 2026-10-28T09:15:25Z (EDITED 2026-03-16)

### FAQ facts
1. Clicks need the Cost tab authenticated. "collected once you have authenticated cost, clicks and impressions collection in the Cost tab"
2. Missing installs, first check: import `first_open`. "make sure that the first_open conversion event is imported"
3. Link ID must match. "Ensure the Link ID in AppsFlyer matches the Link ID in Google Ads."
4. One Link ID only. "AppsFlyer only works with one Link ID."
5. Conversion delay: "Conversions can take up to 6 hours to appear after performing the event."
6. Event postback setting: "select All media sources, including organic, to ensure Google Ads receives event data"
7. `session_start` is recommended for re-engagement campaigns, "not mandatory" for user acquisition.
8. Uninstalls: "Map the af_uninstall event as a Custom event in Google Ads setup window."
9. Google's window: "started with ad engagement and lasting 30-90 days"
10. Data levels shown: "campaign, channel, adset, and geo"
11. Google is an SRN. "Google is an SRN (Self Reporting Network)."
12. Android needs GAID. "make sure that your app supports GAID (Google Advertising ID) collection"
13. iOS search limitation: "Google Ads itself can't self-attribute iOS installs from search campaigns as the clicks come from mobile web sources"
14. User-level retention: "Google Ads requires attribution providers to delete its user-level data 6 months after the install."
15. Consequence: events after 6 months "are counted as organic"; "Past aggregate data remains the same."
16. Parallel tracking needs `{lpurl}` and the params `af_android_url`, `af_ios_url`, `af_web_dp`; "af_dp should not be used".

### Discrepancy table (both iOS and Android), as written
17. Modelled conversions: Google "does not show ICM-based modelled installs"; AppsFlyer "shows modelled installs generated by Google ICM (probabilistic claims)".
18. Assisted installs: Google "attributes all installs following engagements with Google Ads, within their attribution window"; "AppsFlyer attributes the last click in a user's journey and treats engagements before it as assists."
19. Install record time: "Google Ads attributes the conversion to the Click time." vs "AppsFlyer attributes the conversion to the launch time (app open)."
20. Time zones: "Varies - based on location" on both sides.
21. Attribution window: Google "30 Days"; AppsFlyer "set for 30 days by default (can be modified)".
22. View-through: Google shows VT "only ... in the All conversions column and not in the Conversions column"; AppsFlyer shows "total installs number, click installs and VT installs".
23. Reinstalls: "Google Ads show reinstalls as a session_start conversion." vs AppsFlyer shows them "as part of its retargeting data".
24. In-app events: Google uses click time; "In the AppsFlyer dashboard in-app events are attributed according to the install time. In Raw Data Reports ... according to the time of the event."
25. Validation rules: "Google receives all information from AppsFlyer regardless of validation rules."
26. Cost by channel: AppsFlyer "only attributes conversions from YouTube and display channels in iOS AC. As a result, the overall CPI in AppsFlyer is higher."
27. SKAN installs: "From Google Ads API V10+, AppsFlyer only displays installs from postbacks with the did_win=TRUE."
28. first_open and DMA: if DMA is implemented incorrectly on the AppsFlyer side, events are "reported as non DMA consented and Google not to claim them".
29. Retargeting events: "AppsFlyer counts ad_type=ClickToDownload as a UA conversion event rather than as a re-engagement."
30. Compare like with like: use Google data "imported from 3rd party analytics (AppsFlyer)"; Firebase or Google Play imports are "not fully comparable".

### NOT STATED in this article
- NOT STATED: an expected discrepancy percentage; separate iOS-only or Android-only tables (only "Both iOS and Android" exists in the text); the view-through window length.

### Changes / dated notes
- "Clicks and impressions data from Google Ads was made available during August 2018, first for Android apps and later on for iOS apps."
- "From Google Ads API V10+" (SKAN did_win handling).
- File header: EDITED 2026-03-16, UPDATED 2026-10-28.

---

## Protect360 anti-fraud guide
- Article id: 218254203
- URL: https://support.appsflyer.com/hc/en-us/articles/218254203
- UPDATED: 2026-12-09T14:15:11Z (EDITED 2025-09-17)

### Model: two layers
1. Summary: "Protect360 provides app owners with real-time fraud protection and post-attribution detection."
2. Method: "Uses AppsFlyer scale, machine learning, and behavioral analysis"
3. Levels: "Guards marketers from fraud at the device, publisher, and media source levels."
4. The user is unaffected. "app installs complete normally, and only attribution recording is affected"
5. Real-time blocking: "before attribution, the install is identified as coming from a fraudulent media source and is blocked from attribution"
6. Follow-on events: "Subsequent in-app events from the same user are blocked."
7. Blocked data is outside normal dashboards. "Are not included in AppsFlyer attribution and dashboards because they were never attributed."
8. Networks are told why. "Blocked install postbacks are sent to media sources, with the blocking reason"
9. Post-attribution window: "can be identified on the day of the install, and up to 7 days after (8 days total)"
10. Attributed installs are not erased. "Once attributed, an install can't be erased."
11. Month rule: past installs "From the start of the current calendar month until the present, are labeled as post-attribution fraud".
12. Earlier months: "From before the start of the current month, are not changed."
13. Billing: "As of January 2020, advertiser invoices are credited for the attribution fees of these installs."
14. Fraudulent UA reinstalls are reassigned. "reassigning the install to an Organic source"

### Fraud types named and defined (table)
15. Device ID reset fraud: "Device ID is constantly reset by the fraudster on the same physical device"; handled by identifying "abnormal rates of new devices".
16. Install hijacking: "Fraudsters plant malware on mobile devices that alerts when a download of an app takes place. Instantly a click is sent"; handled by blocking "clicks with a very quick CTIT (Click To Install Time) and based on Google Play Server-Side API".
17. Click hijacking: "Malware identifies an install attribution link click and instantly sends another click"
18. Click flooding: "large numbers of fraudulent clicks are sent, with the purpose of delivering the last-click prior to installs"; handled by blocking "clicks from site IDs with a low conversion rate and long CTIT".
19. Behavioral anomalies: "inconsistent and abnormal post-install activity"; "Non-human behavioral patterns are identified in near real-time".
20. IP denylists: "denylisted on a daily basis based on up to date data received from third party global provider Digital Element"; "enabled for all apps".
21. SDK authentication: "Fraudsters send fake SDK messages to simulate valuable user actions."; "A proprietary hashing protocol"; "enabled for all apps".
22. Store validations: "install validation on iTunes and in-app purchase validation for both iTunes and Google Play".
23. Thresholds are withheld. "The exact time values cited above, are withheld to protect our clients."

### Outcomes table
24. Fake install, real time: "Blocked in real-time" (install and events). Post-attribution: "Marked in the Post-Attribution Installs report".
25. Install attribution hijacking, real time: "Attribution is corrected to the last valid source".
26. Hijacking events correction window: "In-app events are corrected to the last valid media source for 30 days from the install."
27. Fraudulent in-app event: blocked in real time, or "Marked in the Post-Attribution In-App Events report".

### Dashboard, raw data, validation rules
28. Dashboard views: Installs are "LTV-based"; In-app events are "Activity-based".
29. Raw data routes: "available via Pull API, Export Data, and Data Locker (a premium feature)"
30. Blocked reports: "Installs, clicks, and in-app events of users whose attribution was blocked"
31. Post-attribution reports: installs "attributed to a media source, but later found to be fraudulent", plus in-app events.
32. Post-attribution reports are account level and not on Export Data. "Post-attribution reports are on the account level per media source"
33. Validation Rules: "set conditions to block certain installs, block attribution ... or block in-app events"
34. Freshness: dashboard "Updated Daily"; blocked reports "Update continuously in near real-time"; "Post-attribution: Daily using UTC."
35. Time zone: app-specific if all apps match, else "the dashboard defaults to UTC".
36. Table limit: "Tables limited to maximum 20,000 rows."
37. Partners: "Protect360 dashboard and raw data access require advertiser permission."
38. No retroactive install update elsewhere. "install data on the overview page and all other reports outside Protect360 dashboard does not update retroactively"
39. Reinstall fraud: "Fraud data for re-installs is only available in raw data."
40. Reconciliation cadence: "At the start of each month contact the account manager in each ad network where fraud occurred."
41. Covers owned media. "Protect360 detects and blocks fraud coming from custom attribution links"

### Signals and benchmarks (disclosed numbers)
42. Device coverage: "AppsFlyer identifies over 98% of mobile devices globally."
43. New device rate signal: "a high percentage of unknown new devices is a strong indication of fraud by click farms"
44. Exception: pre-installed apps "usually have extremely high rates of new devices".
45. LAT base rate: "Approximately 15% of iOS users and 10% of Android users take this choice."
46. Loyal user ratio signal: "a relatively low percentage is a strong indication of fraud"
47. Conversion rate benchmark: "Normal Conversion Rates are between 0.5% to 35%."
48. Suspect rule: sources with "25% or less of the average conversion rate of the app".
49. Assists rule: "assists ratio is 50% higher than the average assists ratio of the app are considered suspicious"
50. CTIT norm: "around 70% of normal installs take place within 1 hour of the ad engagement"
51. CTIT benchmark 1: "Over 60 minutes values should be around 30%. Suspect sources who have more than 50%"
52. CTIT benchmark 2: "Over 5 hours values should be around 20%. Suspect sources who have more than 40%"
53. Sample size: "Sources with less than 30 installs, or even 50, are not significant enough"
54. Loyal user default and advice: "The default definition for Loyal users is 3 or more launches of the app." Fraudsters "use it to fake high rates of loyal users".
55. Organic spikes can be fraud: "Failed attribution fraud", "Non-attribution fraud", or "SDK integration issues".

### NOT STATED in this article
- NOT STATED: the exact blocking thresholds (explicitly withheld); the terms "device farms", "bots" and "SDK spoofing" as defined rows (the text uses "click farms", "Device farm indicators", "bots and behavioral anomalies", and "SDK authentication"; no separate definitions).
- NOT STATED: that Protect360 itself is a paid/premium product (only Data Locker is called "a premium feature" here); price.
- NOT STATED: validation rule syntax or examples (one sentence only; the Meta article gives a geo example).
- NOT STATED: the list of blocking reason codes ("Additional blocking reasons are explained in the raw data article").

### Changes / dated notes
- "As of January 2020, advertiser invoices are credited for the attribution fees of these installs."
- Protect360 V2 vs V1: post-attribution fraud added, "Anomaly Insights" added, "advanced detection" tab removed (no date given).
- File header: EDITED 2025-09-17, UPDATED 2026-12-09.

---

## About the Enhanced attribution model
- Article id: 41442782045073
- URL: https://support.appsflyer.com/hc/en-us/articles/41442782045073
- UPDATED: 2026-11-03T07:39:39Z (EDITED 2026-03-19)

The article is short; these are all the facts it supports.

1. What it is: "improves attribution accuracy by attributing only eligible clicks and impressions when click and impression flooding is detected on the device"
2. Purpose: "combats engagement flooding by only considering signals that reflect real user engagement for attribution"
3. Key consequence: "attribution is based on the last eligible click, which is not necessarily the most recent click"
4. Always on, no action. "works continuously in the background and applies to all relevant traffic without requiring any action from advertisers or partners"
5. Mechanism: "When AppsFlyer detects a flooding pattern during the attribution process, an additional model helps select eligible engagements."
6. Scope: "across both acquisition and retargeting flows"
7. New raw data metric: "Total candidates for attribution is a metric displayed in raw data reports."
8. What it counts: "the number of engagements that would have entered the attribution competition before enhanced attribution and Protect360 fraud detection logic are applied"
9. It exceeds contributors. "the total number of candidates can be significantly higher than the number of contributors"
10. It is not users. "It does not represent the number of devices or users."
11. Organic can be above zero. "The metric can also be greater than zero for organic installs"
12. Protect360 surfaces: "Average engagements per compromised and non-compromised installs" and "Attribution trends segmented by compromised and non-compromised installs".
13. Opt-in at app level is implied for the dashboard view. "Compromised data starts to appear in the Protect360 dashboard only after an app is added to Enhanced attribution."
14. History can still show. "compromised and non-compromised data can still be shown for historical timeframes"

### NOT STATED in this article
- NOT STATED: what makes an engagement "eligible", any threshold, the raw field API name for "Total candidates for attribution", launch date, whether it is paid, how an app is "added".

### Changes / dated notes
- None. File header: EDITED 2026-03-19, UPDATED 2026-11-03.

---

## Click to install time (CTIT) - AppsFlyer mobile glossary
- Article id: glossary-ctit
- URL: https://www.appsflyer.com/glossary/ctit/
- UPDATED: NOT STATED (the local file has only "URL-SLUG: glossary-ctit.html" and "READ: 2026-12-10"; no UPDATED line)

The CTIT content on the page is five sentences; the rest is site navigation.

1. Definition: "describes the interval of time between when user clicks on an ad and an app is opened"
2. It ends at app open, not at download. "and an app is opened"
3. Use: "a very handy metric to look at in detecting and preventing mobile ad fraud"
4. Target of the fraud: "bad actors looking to fake last clicks"
5. Nature: "CTIT is a type of distribution modeling that is used in the detection of install hijacking and click flooding."
6. Very short CTIT indicates install hijacking: analyses look "for a volume of installs during the first 3-10 seconds after the click".
7. Very long, flat CTIT indicates click flooding: "nearly flat distribution at scale between hours 2 and 24, as well as between days 2 and 7 after install"
8. Importance: "one of the first and key measurements to examine when analyzing potential fraud attempts on your traffic"
9. A heading "Protect360 CTIT rate" appears with no body text beneath it in the saved copy.
10. Related glossary links on the page: "Mobile attribution", "Mobile ad fraud", "Install hijacking", "Click flooding".

### NOT STATED on this page
- NOT STATED: the shape of a normal CTIT distribution (the Protect360 guide gives "around 70% of normal installs take place within 1 hour"); any blocking threshold; a publication or update date.

### Changes / dated notes
- None on the page. The only date-like text is a promo for a "User acquisition (UA) toolkit for 2023".
