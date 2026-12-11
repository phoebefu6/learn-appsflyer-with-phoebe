# Digest: privacy (SKAN, ATT, AAP) and retargeting

Verified-facts digest of six locally saved AppsFlyer Help Center articles (text files in this folder, read 2026-12-10).
Every fact carries a short verbatim quote from the saved file. "NOT STATED" means the article is silent - do not fill from memory.
Quotes are copied as they appear in the saved text, including AppsFlyer's own typos.

---

## 1. Retargeting attribution guide

- Article id: 207033786 (file `hc-207033786.txt`)
- URL: https://support.appsflyer.com/hc/en-us/articles/207033786
- UPDATED: 2026-12-09T14:42:48Z (EDITED: 2026-11-16T07:08:08Z)

Facts:

- Retargeting attribution is triggered by engagement with a retargeting attribution link or deep link. "when a user engages with a retargeting campaign by clicking on a retargeting attribution link or deep link."
- Re-engagement definition: the app is still on the device. "the media source motivating the user to open the app is credited with a re-engagement."
- Re-attribution definition: the app was uninstalled and the user reinstalls inside the re-attribution window. "Re-attribution (AKA retargeting reinstall): If the app is not on the user device (meaning the user uninstalled the app)"
- SRNs report re-engagements by API, non-SRNs by attribution link. "SRN retargeting re-engagements are reported by API and those of non-SRNs by attribution link."
- Double attribution: for the length of the re-engagement window, in-app events are credited to both the retargeting source and the original UA source. "This means it's attributed to both the retargeting media source and to the original UA media source, if known."
- In double attribution the retargeting campaign is primary and the UA campaign is non-primary. "in-app events are attributed to both the retargeting (primary) and UA (non-primary) campaigns"
- Sessions are double attributed too, not only in-app events. "Retargeting in-app events and sessions are double attributed."
- Re-engagement window default is 30 days. "Default: 30 days"
- Re-engagement window range. "Range: 1-23 hour/1-90 days/lifetime"
- The re-engagement window is set with the link parameter `af_reengagement_window` (example `af_reengagement_window=60d`, `af_reengagement_window=lifetime`). "This sets the af_reengagement_window parameter on to the attribution link. The parameter can be added manually."
- Lifetime meaning. "Lifetime: Persists until the user either uninstall or performs another re-engagement"
- The re-engagement window starts at the first app open after the retargeting engagement. "The window begins when the user opens the app for the first time after engaging"
- A new re-engagement (not blocked by an exclusion window) ends the current window at once. "the current re-engagement window ends immediately and a new re-engagement window begins."
- For a re-attribution the window is unlimited, like an install. "The attribution window duration is unlimited in time (similar to installs)."
- Changing the window is not retroactive. "It has no impact on existing re-engagements."
- Retargeting click lookback: default 7 days, range 1-23 hours or 1-30 days, parameter `af_click_lookback` (example `&af_click_lookback=14d`). "Range: 1-23 hours/1-30 days"
- Retargeting view-through lookback: default 1 day, range 1-23 hours or 1-7 days, parameter `af_viewthrough_lookback` (example `&af_viewthrough_lookback=5h`). "Range: 1-23 hours/1-7 days"
- Minimum inactivity period: no default, 0-30 days, set per partner, blocks both re-engagement and re-attribution. "Don't record a re-engagement or re-attribution during the exclusion window."
- Minimum inactivity is set on the partner integration, not app settings. "Where set: Integrated partners settings page in the Integration tab."
- Minimum time between re-engagement conversions: no default, range 1-23 hours or 1-30 days, set in App settings. "only after the minimum elapsed time can a further re-engagement be recorded."
- That minimum-time setting does nothing when the re-engagement window is shorter than it. "This setting has no impact in cases where the re-engagement window is shorter than the duration of this setting."
- `is_retargeting` on a link: required, set to true; the partner toggle "Enable retargeting settings" appends it. "This modifies the attribution link to a retargeting URL, by appending is_retargeting=true to the link."
- "Is retargeting" raw-data column. "TRUE for retargeting conversions and events"
- "Retargeting conversion type" raw-data column holds one of two values: Re-engagement or Re-attribution. The article names the field `retargeting_conversion_type` and the value `re-attribution`. "is equivalent to retargeting_conversion_type=re-attribution"
- "Conversion type" (`conversion_type`) values are Install, Reinstall, Re-engagement, Unknown; "Campaign type" (`campaign_type`) values are UA, Organic, Retargeting, Unknown. "If conversion_type= reinstall and campaign_type=retargeting"
- Data Locker uses different event-name values in the retargeting conversions report. "install means re-attribution"  (and, next line, "retargeting means re-engagement")
- AppsFlyer ID behaviour: a re-attribution gets a new AppsFlyer ID; a re-engagement keeps the same one. "Re-attributions: A new AppsFlyer ID"
- "Install time" in a retargeting report is not the original install. "The first app launch after the re-engagement or re-attribution."
- Contributor fields are not populated for re-engagements. "Unavailable for re-engagements"
- Two switches are needed for re-engagement: the app-level setting and the partner toggle. "The partner's Re-engagement attribution toggle and Re-engagement attribution in App settings must be turned on."
- The re-attribution partner toggle is independent of app settings. "This toggle doesn't depend on app settings."
- Dashboard: Analyze > Overview, View type = Retargeting; metrics are LTV-based. "Click View type, then select Retargeting."
- Retargeting click counts exclude SRN and push clicks. "Clicks from SRNs or from push notifications are not included in the count."
- A retargeting link can produce a UA install (non-users, or past users after the re-attribution window expired). "Some clicks result in new installs which are attributed as user acquisition."
- The generated retargeting URL is not stored. "Note: The URL does not persist and can't be saved."

NOT STATED in this article:

- NOT STATED in this article: whether retargeting is a paid or premium feature. No pricing, plan or premium wording appears anywhere.
- NOT STATED in this article: the default length or range of the re-attribution window (only "Where set: App settings").
- NOT STATED in this article: a list of which reports carry double-attributed rows, or a definition of the "Is primary attribution" column beyond one line. The text links out to "double attribution of retargeting events" and only says the P/S column means Primary or Secondary.
- NOT STATED in this article: the raw-data API field names `is_retargeting` (as a column) and `is_primary_attribution` in snake case. The columns appear as "Is retargeting" and "Is primary attribution"; only `is_retargeting` (link parameter), `retargeting_conversion_type`, `conversion_type` and `campaign_type` appear in snake case.
- NOT STATED in this article: the contents of the two example scenario tables (the tables did not survive in the saved text; only the user journeys did).

Changes / dated notes:

- "Starting February 17, 2021, retargeting supports Probabilistic Modeling."
- Legacy note: "For iOS 9, Universal Link App Open code must be implemented."

---

## 2. SKAdNetwork (SKAN) solution guide

- Article id: 360011420698 (file `hc-360011420698.txt`)
- URL: https://support.appsflyer.com/hc/en-us/articles/360011420698
- UPDATED: 2026-12-09T14:37:49Z (EDITED: 2026-06-11T08:38:51Z)

Facts:

- SKAN needs neither IDFA nor ATT consent. "SKAN operates without IDFA or other advertising ID. SKAN functions without the need for ATT consent."
- SKAN 4+ has three measurement windows. "Window 1: 1-2 days" / "Window 2: 3-7 days" / "Window 3: 8-35 days"
- The timing table in the same article labels window 1 as starting at day 0. "0-2 days"
- SKAN 4+ carries fine and coarse conversion values. "For SKAN 4+, there are both fine and coarse conversion values."
- Activity Window (SKAN 3 and below): default 24 hours from first app open; 48 hours as the fallback when devices or networks do not support SKAN 4. "the Activity Window is 48 hours."
- SKAN version by iOS version: iOS 11-13 V1 (installs only, no CV), iOS 14-14.5 V2+, iOS 14.6-16 V3, iOS 16.1+ V4+. "iOS 16.1+: V4+ (has CVs for 3 windows, and both fine and coarse values)"
- SKAN attribution model, click: install within 30 days, first open within 60 days. "clicks an ad, within 30 days installs (downloads) the app, and thereafter, within 60 days opens the app"
- SKAN attribution model, view: install within 24 hours, first open within 60 days. "The user views an ad, within 24 hours installs (downloads) the app"
- Click beats view from V2.2. "Starting SKAdNetwork V2.2, click-through attribution takes priority over view-through attribution."
- Campaign id capacity: 1-100 before SKAN 4; source identifier 1-10,000 from SKAN 4. "From SKAN 4, source identifier is from 1-10,000."
- SKAN does not support organic installs, re-engagement, or mobile web. "Organic installs: SKAN doesn't support organic installs."
- Apple Ads: SKAN versions 1-3 only. "View-through and SKAN 4 support are pending"
- Crowd anonymity: Apple can withhold fine or coarse CVs, source app ID or the full source identifier. "the postback won't include the fine or coarse CVs, nor the source app ID or complete source identifier"
- No user-level data in SKAN reports. "SKAdNetwork reports don't contain user-level identifiers."
- Postback delay, SKAN 4 window 1. "For SKAN 4 measurement window 1: 24-48 hours"
- Postback delay, SKAN 4 windows 2-3. "For SKAN 4 measurement windows 2-3: 24-144 hours"
- Postback delay, SKAN 3. "For SKAN 3: 24-48 hours after the most recent increase in the CV value."
- SKAN 3 timer: 24-hour countdown, reset on every CV increase (not relevant for SKAN 4). "Each time the CV increases, the timer is reset."
- SKAN 3 random delay: 0-24h after the window plus timer. "Random postback delay time. The countdown starts at the end of the period defined by F+G."
- AppsFlyer processing adds 8-32 hours (average 20); dashboard updates by 08:00 UTC. "Meaning processing takes 8-32 hours. Average delay of 20 hours."
- Total elapsed time examples: 32-104h (24h activity window), 80-128h (SKAN 4 window 1), 200-344h (window 2), 872-1016h (window 3). "The total time that can elapse"
- SKAN 4 windows can be locked early in Conversion Studio. "Window can be locked before 2 days in Conversion Studio"
- Only one SDK may set conversion values. "Only the AppsFlyer SDK should have the ability to set conversion values."
- Minimum SDK version cited in troubleshooting: 6.2.6+. "Verify that your SDK version is 6.2.6+."
- Validation: Apple signature plus transaction ID uniqueness. "Uses the transaction ID field to validate that postbacks are unique."
- Organic in the SKAN dashboard is derived, A minus B (all SDK installs minus SKAN postback installs). "Data of all installs reported by the SDK minus non-organic installs reported by SKAdNetworks."
- Apple Ads caveat: non-organic in the traditional dashboard, but counted inside organic in the SKAN dashboard. "in the context of SKAdNetwork, they form part of the organic metric."
- SKAN dashboard traits: timezone UTC, currency USD, daily freshness, history from 2020-09-16. "Earliest date, availability of iOS 14 (September 16, 2020)"
- Agencies are not supported for SKAN ad-network enabling. "agencies mustn't enable ad networks running SKAdNetwork campaigns."
- Premium: SKAN raw data via Data Locker and SKAN via Push API are premium; the two aggregated API reports are not. "Yes. Raw data required. Data Locker subscription isn't required."
- Partner postbacks for SKAN 4 cover window 1 only. "for SKAN 4, postbacks are sent only for window 1"
- Transaction ID is shared with partners only with advertiser permission. "Because the transaction ID can be used to decode your CV, we don't share it without your permission."
- Geo can mislead from iOS 14.6 on. "this address is a proxy address and doesn't truly represent the user geolocation."
- Measurement modes table here: SKAN 4.0 [Best practice]; Custom 12h-63 days; Revenue [Default][Legacy] 24h; Conversion [Legacy] 1-6 events 24h; Engagement [Legacy] 24h; Decode 12-1512h. "12-1512h (63 days)"

NOT STATED in this article:

- NOT STATED in this article: the number of bits in the conversion value or the 0-63 range as such (see the Conversion Studio article). It only shows revenue ranges that top out at 63 units.
- NOT STATED in this article: the coarse value names (low / medium / high).
- NOT STATED in this article: any crowd anonymity tier numbers, install-count thresholds, or tier names. It says "Apple privacy tier limits" and links out.
- NOT STATED in this article: Single Source of Truth, double counting between SKAN and AppsFlyer attribution, or `af_attribution_flag`. It only links to viewing "AppsFlyer attribution side-by-side with SKAN attribution".
- NOT STATED in this article: AdAttributionKit (not mentioned at all).
- NOT STATED in this article: lockWindow as an API name (only "Window can be locked").

Changes / dated notes:

- "Starting iOS 15 we recommend that you send SKAN postback copies to AppsFlyer."
- "Starting iOS 14.6, this address is a proxy address"
- Historical data floor: "availability of iOS 14 (September 16, 2020)"
- Apple Ads: "View-through and SKAN 4 support are pending" (undated).

---

## 3. SKAN Conversion Studio

- Article id: 4403727223185 (file `hc-4403727223185.txt`)
- URL: https://support.appsflyer.com/hc/en-us/articles/4403727223185
- UPDATED: 2026-12-09T14:38:02Z (EDITED: 2026-04-26T06:04:28Z)

Facts (essentials only):

- SKAN 3 and below: one postback; CV is 6 bits, 64 values. "The CV is limited to 6 bits, resulting in 64 possible values (0-63)."
- SKAN 4: three postbacks. "there are 3 postbacks that arrive after each of the 3 windows ends, after days 2, 7, and 35"
- Fine CV exists in window 1 only (the same sentence adds "Windows 2 and 3 don't have fine CVs"). "Window 1, the fine CV is limited to 6 bits, resulting in 64 possible values (0-63)."
- Coarse CV exists in all three windows and has three values. "the coarse CV is limited to a CV of low, medium, or high."
- Windows do not overlap. "window 2 measures days 3-7 post-install, not days 0-7."
- Measurement windows: "Window 1: 1-2 days" / "Window 2: 3-7 days" / "Window 3: 8-35 days"
- SKAN 4.0 is the default and best-practice mode in this article. "By default, AppsFlyer displays SKAN 4 on the Conversion Studio."
- Fixed (legacy) modes closed to new apps. "Fixed modes are unavailable for new apps starting from 23/06/2024."
- Activity Window (SKAN 3 and below, Custom and fixed modes): default 24 hours; default timer 12-72 hours; Custom window up to 63 days. "Range: 12-1512 hours (63 days)"
- Fallback when device or network lacks SKAN 4. "the Activity Window is 48 hours."
- iOS timer: 24 hours, reset whenever the CV increases; measurement stops when either timer hits 0. "Each time the conversion value increases, the timer is reset."
- Postback timing after the iOS timer (SKAN 3). "The postback is sent 0-24 hours after the iOS timer expires."
- Install time is estimated, not known. "Install time = Postback arrival time - [Average last-active range] - [iOS postback delay]"
- The iOS postback delay used in that estimate is a constant 36 hours. "iOS postback delay: [24 + 48 ] / 2 = 36."
- Raw data exposes the last-active range as `min_install_time` and `max_install_time`. "available in raw data reports in the min_install_time and max_install_time columns"
- If the activity window is over 24 hours the user must be active once per interval, or iOS ends measurement early. "the user must be active in the app at least once per interval."
- Crowd anonymity is applied by iOS, before the CV goes into the postback. "iOS considers Apple crowd anonymity before populating the CV in the postback."
- Actions after a window closes are ignored. "User actions occurring after the end of a window are disregarded."
- Lock window: SKAN 4+ only, one per window, two conditions (Time, or High coarse value). "High coarse value: As soon as the high coarse value is reached, the window closes."
- Time-based lock needs an app open. "The lock based on time doesn't take effect unless the user opens the app."
- Cost of locking early: weaker install-time estimates. "locking the window early could affect the precision of install time estimates."
- Coarse CV rule for window 1. "Low CV must be a user session to ensure the postback is sent."
- Coarse CV components: only Revenue and In-app event; up to 10 measurement components. "Only Revenue and In-app event measurement components are available."
- Coarse with several measurements is an AND. "all events must happen for course value to be encoded."
- Single Source of Truth (SSOT) is how SKAN relates to AppsFlyer attribution: it flags and deduplicates installs seen by both. "The SSOT mechanism flags (and deduplicates) installs reported by more than one attribution matching method."
- SSOT field in SKAN raw data is `af_attribution_flag`. "If true, the user was attributed by both SKAN and another method."
- SSOT is optional, spends CV space, and surfaces in the Overview dashboard SSOT view, SKAN raw data, and SKAN aggregated attribution API reports. "AppsFlyer Overview dashboard SSOT view"
- SSOT mapping patterns: Half and half (default) or Pairing. "Half-and-half (default)"
- Revenue is reported as a range average, not the real amount. "The revenue recorded equals the average value of the range."
- Ranges exclude the lower bound and include the upper bound; amounts are USD. "The lower value isn't included in the range; however, the upper value is included."
- Meta ads needs at least four revenue ranges. "If you run campaigns on Meta ads, you must have 4 or more ranges."
- Overall revenue uses the event `af_skad_revenue`; do not map it when measuring revenue per in-app event. "af_skad_revenue shouldn't be mapped."
- CV capacity formula: (activity duration / interval) x (revenue ranges + 1) x (in-app event ranges + 1) x (funnel steps + 1), capped at 64. "the maximum number of available conversion values is 64."
- Priority component: up to 63 priorities; priority 1 is highest. "You can set 1-63 priorities."
- Turning SKAN measurement off stops the SDK calling `registerAppForAdNetworkAttribution` and `updateConversionValue`. "If off, the SDK does not call iOS SKAN functions like registerAppForAdNetworkAttribution, updateConversionValue."
- CV decrease (SKAN 4 only): CV increases by default; "Allow conversion decrease" lets negative revenue lower it. "By default, CV is set to increase."
- After a config change, data is unreliable for a period. "for the next 48-72 hours, data in the dashboard and raw data reports is ambiguous."
- Setting changes take effect at midnight UTC; layout refresh by 05:00 UTC. "they begin to take effect from 00:00 AM UTC and a transition period begins."
- S2S: always on in SKAN 4 and Custom, unavailable in Decode, must be switched on in legacy modes; anonymized users cannot use S2S. "SKAN 4 and Custom: S2S is always on."
- Permissions: admin or a user with Manage permission saves settings. "Only an admin can save Conversion Studio settings."
- Mapping CSV columns: `app_id`, `conversion_value` (0-63 or Low, medium, or high), `event_name`, `min_event_counter`, `max_event_counter`, `min_event_revenue`, `max_event_revenue`, `min_time_post_install`, `max_time_post_install`, `last_config_change`. "The date you saved the configuration in the SKAN Conversion Studio."
- Schema analysis thresholds: revenue error flag above 3 percent; event frequency flag below 3 percent of installs; CV usage over the last 7 days of postbacks. "Displays the frequency of each conversion value over the last 7 days of postbacks."
- Conversion Studio API copies a schema one app per call, SKAN 4 or Custom only, not for agencies. "SKAN Conversion Studio API isn't available for agencies."

NOT STATED in this article:

- NOT STATED in this article: postback delay hours for SKAN 4 windows (24-48h and 24-144h are in the SKAN solution guide, not here).
- NOT STATED in this article: any crowd anonymity tiers, tier numbers, or privacy thresholds. Only the one sentence that iOS considers crowd anonymity.
- NOT STATED in this article: `lockWindow` as a code or API name. The feature is called "Lock window" (UI toggle) only.
- NOT STATED in this article: `updatePostbackConversionValue` or any SKAN 4 API method name; only `registerAppForAdNetworkAttribution` and `updateConversionValue` are named.
- NOT STATED in this article: how coarse values map to the source identifier digits, or anything about the 2/3/4-digit source identifier.
- NOT STATED in this article: AdAttributionKit.
- NOT STATED in this article: whether Conversion Studio or SSOT is a paid feature.

Changes / dated notes:

- "Fixed modes are unavailable for new apps starting from 23/06/2024." (repeated three times in the article)
- "Once you start using SKAN 4 measurement mode, it isn't recommended to change back to an earlier mode." (undated)

---

## 4. Send SKAN and AdAttributionKit postback copies directly to AppsFlyer (iOS 15+)

- Article id: 4402320969617 (file `hc-4402320969617.txt`)
- URL: https://support.appsflyer.com/hc/en-us/articles/4402320969617
- UPDATED: 2026-12-09T14:37:42Z (EDITED: 2025-12-31T09:07:08Z)

This article is short (35 lines), so it yields fewer than 12 facts.

Facts:

- Postback copies exist from iOS 15. "Starting iOS 15, configure your app to send postback copies to AppsFlyer"
- Purpose: validate the CV and postback integrity. "Doing so enables AppsFlyer to validate the conversion value (CV) and verify postback integrity."
- In this article "SKAN" covers both frameworks. "references to SKAN include both SKAdNetwork and the latest AdAttributionKit (AAK) framework."
- Why the CV can be tampered with. "The CV, in postbacks, is neither encrypted nor part of the postback signature."
- Consequence for network-reported CVs. "the CV as reported by the ad network can't be validated and is open to manipulation."
- AppsFlyer forwards the copies onward by Push API. "AppsFlyer will forward the postback copies using Push API to endpoints defined by you."
- Required for Apple Ads SKAN reporting. "Mandatory for Apple Ads: forwarding postbacks is required for AA SKAN reporting (iOS 15+)."
- Only one endpoint is allowed. "According to Apple's documentation, you can set a single SKAN postback endpoint."
- Setup is a developer change in the next app version. "add AppsFlyer as a SKAN and AdAttributionKit postback endpoint in the next app version."
- Copies start only from the published version. "Postbacks will be sent to AppsFlyer as the new version becomes published (not from TestFlight)."
- Network postbacks are still needed. "AppsFlyer must still receive ad network postbacks as they contain additional data provided by the ad network"
- Only the network can name the campaign. "only the ad network can map the SKAN campaign ID to the campaign name."
- Devices below iOS 15 send no copies. "Postback copies aren't sent from devices running earlier versions."
- Extra benefits listed: redownload metrics, publisher app data, touch-type engagement. "some ad networks don't share redownload data with AppsFlyer."
- Dashboard lag after setup. "it may take a couple of days for it to show on the dashboard."
- Apps with no SKAN traffic keep seeing the not-set-up warning even after setup. "Apps that don't have SKAN traffic will see the following message even after completing setup"

NOT STATED in this article:

- NOT STATED in this article: what AdAttributionKit is, how it differs from SKAdNetwork, or which iOS version introduced it. It is only called "the latest AdAttributionKit (AAK) framework".
- NOT STATED in this article: the AppsFlyer endpoint URL, or the Info.plist key name used to register it.
- NOT STATED in this article: whether postback copies or the Push API forwarding are premium features.
- NOT STATED in this article: postback timing, conversion value bits, or measurement windows.

Changes / dated notes:

- No dated notices in the body. The only version marker is "Starting iOS 15".

---

## 5. ATT implications (iOS 14+) and deprecation of LAT

- Article id: 360014090597 (file `hc-360014090597.txt`)
- URL: https://support.appsflyer.com/hc/en-us/articles/360014090597
- UPDATED: 2026-12-09T14:37:40Z (EDITED: 2023-12-06T00:00:59Z)

Facts:

- ATT replaces LAT from iOS 14. "Starting iOS 14 iOS uses ATT to determine user privacy preferences and Limit ad tracking (LAT) is deprecated."
- The source of the status values is Apple's ATTrackingManager. "Apple ATTrackingManager (ATT) provides the status values for app tracking authorization."
- AppsFlyer learns ATT status from two sources: SDK V6+ in the app, or advertiser API (for example S2S). "AppsFlyer SDK V6+ embedded in the app."
- The raw-data field is called ATT and is opt-in: it must be explicitly requested. "ATT is available in raw data reports. You need to explicitly request it as follows:"
- Pull API: add ATT to the additional fields parameter. "Add ATT to the additional_ fields parameter in your Pull API requests."
- Export Data page, Data Locker and Push API each need ATT selected or added to the field list. "In the Data Locker configuration page, explicitly add ATT to the field list."
- Without IDFA the field is zero-filled. "If IDFA is not available it is populated with zeros."
- Apple value `not_determined`: the default; IDFA available on iOS 14-14.4, not available from iOS 14.5. "Starting iOS 14.5: Not available"
- Apple value `restricted`: IDFA not available; decided by Apple, not by the user. "This is determined by Apple based on the iTunes account and is not related to user behavior."
- Apple value `denied`: IDFA not available; three causes (prompt answer, device master switch off, LAT was on before iOS 14). "Before installing iOS 14 on the device, LAT was on"
- Device-level master switch name. "The user turned off Allow Apps to Request to Track (master switch at the device level)"
- Apple value `authorized`: IDFA available. "The user explicitly gave consent."
- AppsFlyer-defined values carry the prefix af. "They are indicated by the prefix af in the table."
- `af_unknown`: advertiser sent a value outside the spec; IDFA availability is iOS version-dependent. "ATT value was reported by the advertiser but is not a known value per the ATTrackingManager specification"
- `af_authorized`: IDFA available; device below iOS 14, or event had IDFA but no ATT. "The event reported contained IDFA but not ATT."
- `af_unavailable`: no ATT reported and no IDFA. "ATT was not reported in the event by the advertiser and IDFA is not available."
- SDK V5.X cannot read ATT. "AppsFlyer SDK version V5.X is unable to get ATT and did not get IDFA"
- Is LAT until iOS 13: true means IDFA not available. "If true, the user-enabled Limit Ad Tracking, IDFA is not available."
- Is LAT from iOS 14: ignore it. "Disregard the Is LAT value and use ATT instead."

NOT STATED in this article:

- NOT STATED in this article: `waitForATTUserAuthorization`, any timeout value, or anything about when the SDK should start relative to the ATT prompt.
- NOT STATED in this article: the lowercase raw-data column name `att`. The field is written "ATT" throughout.
- NOT STATED in this article: what attribution method is used for non-consenting users (probabilistic modeling, SKAN, aggregated data). The article covers status values only.
- NOT STATED in this article: IDFV behaviour.
- NOT STATED in this article: the LAT-to-ATT translation table. The heading "How LAT translates to ATT in iOS 14" is the last line and has no body in the saved text (probably an image).
- NOT STATED in this article: consent rates or any numeric benchmark.

Changes / dated notes:

- No dated notices. Version markers only: iOS 14, iOS 14.5 (`not_determined` loses IDFA), iOS 13 (last version where Is LAT applies). Note the article was last edited 2023-12-06.

---

## 6. Apply Aggregated Advanced Privacy framework

- Article id: 360018515798 (file `hc-360018515798.txt`)
- URL: https://support.appsflyer.com/hc/en-us/articles/360018515798
- UPDATED: 2026-12-09T14:39:53Z (EDITED: 2026-06-11T10:21:55Z)

Facts:

- What AAP is for. "to control which attribution data is made available to partners and ad networks"
- Who it covers: iOS 14.5+ users without ATT consent. "users running iOS 14.5+ who have not granted ATT consent will not be available to advertisers or partners."
- Benchmark is Apple ATT. "AAP utilizes the Apple App Tracking Transparency privacy levels as a minimum benchmark for its privacy-preserving thresholds."
- Even with AAP off there is a floor. "Even when AAP is off, user-level data cannot be used to uniquely identify a device."
- Aggregate data is untouched. "AAP has no impact on the availability of aggregated attribution data and analytics reports to advertisers and partners."
- Tools affected: Data Locker, raw data Pull API, Push API, dashboard export page, postbacks to networks, and the GCD API. "If AAP is on, the raw data is affected, and some fields are restricted or unavailable."
- Media sources: it applies to paid media (integrated ad networks). "Paid media includes mobile ad networks with integrations in the AppsFlyer platform with whom advertisers run campaigns."
- Owned media is exempt. "owned media user-level attribution data is available to advertisers irrespective of the user ATT consent status."
- Owned media examples: email, cross-promotion, push; ad-network campaigns never count as owned. "In AppsFlyer, campaigns using ad networks aren't regarded as owned media."
- Consent is needed on both sides for app-to-app paid media: user-level data only when publisher app and advertiser app are both Authorized; any other combination gives limited data. "Limited attribution data for advertisers"
- Web-to-app: only the advertiser app's ATT status counts (publisher is N/A), and the link must carry `af_media_type=web` or `af_media_type=app`. "the af_media_type=web or af_media_type=app parameter must be used."
- Limited data for advertisers, what stays: device-level identifiers. "Available: Device-level identifiers. (IDFA is available if user consent is given.)"
- Limited data for advertisers, what goes: link attribution parameters such as `pid` and `c`. "Unavailable: Attribution parameters received via publisher attribution link (for example, pid and c)."
- This state is nicknamed restricted media source. "List of fields restricted and unavailable to advertisers AKA restricted media source."
- Limited data for partners, what stays. "Available: Aggregated campaign details."
- Limited data for partners, what goes: AppsFlyer ID, Custom data, CUID, Click ID, IDFA, IDFV, User-agent, IP address. "such as AppsFlyer ID, Custom data, Customer user ID (CUID), Click ID, IDFA, IDFV, User-agent, and IP address."
- Click, impression and blocked-click data lose identifiers. "User and device-related identifiers aren't available."
- Two toggles: AAP at app level (App Settings page) and Advanced Privacy (AP) per partner. "The AAP is an app-level toggle that controls the Advanced Privacy settings for all partners of the selected app."
- AAP on locks every partner AP toggle on. "the Advanced Privacy toggles for all partners of the selected app are automatically turned on and can't be modified."
- AAP off: partner AP can be set one by one, and earlier partner settings come back. "individual partner-level Advanced Privacy settings revert to their prior status."
- What still works with AAP on. "This includes, for example, Overview dashboards and reporting tools such as Cohort and the Master API."
- Attributed network, consenting user: regular postback with identifiers. "Regular postback containing user-level attribution data including identifiers."
- Attributed network, non-consenting user: AP postback, campaign details only. "It contains campaign details and no identifiers."
- A network without AP integration gets nothing for non-consenting users. "Without integration, no postback is sent for non-consenting users."
- Analytics partners: nothing for non-consenting users. "No postback is sent in the case of non-consenting users."
- Apple Ads exception: install postbacks still go to a non-AP network set to "All media sources, including organic". "Apple Ads still sends install postbacks to the ad network regardless of the Advanced Privacy state"
- Deferred deep linking in paid media must use UDL; legacy GCD does not work for non-consenting users. "The legacy API, which uses GCD, can't be used in the context of non-consenting users."
- Agencies follow the advertiser rules; only advertisers can change AP unless they grant the permission "Change the Advanced Privacy setting". "By default, only advertisers can change the Advanced Privacy setting"
- AppsFlyer flags this as a legal decision. "Nothing stated here is legal advice."

NOT STATED in this article:

- NOT STATED in this article: the full list of restricted or removed raw-data field names. It links out to "List of fields restricted and unavailable to advertisers"; only `pid` and `c` are named as examples.
- NOT STATED in this article: the literal value shown in raw data for a restricted row (for example whether media source reads "restricted"). Only the phrase "AKA restricted media source".
- NOT STATED in this article: whether AAP is on or off by default for new apps.
- NOT STATED in this article: any calendar dates (launch date, enforcement date). The only version marker is iOS 14.5+.
- NOT STATED in this article: a named list of media sources or SRNs it applies to (Meta, Google, etc. are not mentioned). Scope is "paid media" versus "owned media"; Apple Ads appears only in the postback exception.
- NOT STATED in this article: Android. Nothing says whether AAP applies outside iOS.
- NOT STATED in this article: whether AAP is a paid feature.

Changes / dated notes:

- No dated notices. Version marker only: "users running iOS 14.5+".

---

## Cross-article contradictions or surprises

1. Window 1 label. The SKAN solution guide and Conversion Studio both define "Window 1: 1-2 days", but the SKAN guide's timing table says "0-2 days" and Conversion Studio says postbacks arrive "after days 2, 7, and 35". Teach it as "the first two days after install" and show both labels.
2. Which mode is the default. The SKAN solution guide tags Revenue as "[Default] [Legacy]" and SKAN 4.0 as "[Best practice]" only. Conversion Studio tags SKAN 4.0 as "[Best practice] [Default]" and Revenue as "[Legacy]" only, and adds that fixed modes are closed to new apps from 23/06/2024. Conversion Studio looks like the current one; the SKAN guide table looks stale.
3. Custom mode window. SKAN guide: "12h-63 days". Conversion Studio: "12-1512h (default is up to 72 hours, but can be extended)". Same ceiling (1512h = 63 days), different wording about the default.
4. Where the 6 bits live. The 6-bit / 0-63 fact and the low / medium / high coarse names are only in Conversion Studio. The SKAN solution guide never states them, so cite Conversion Studio for both.
5. Where the postback delays live. The 24-48h and 24-144h delays are only in the SKAN solution guide. Conversion Studio gives only the SKAN 3 mechanics (24h timer, then 0-24h) and the 36-hour constant used for install-time estimation.
6. SKAN versus AppsFlyer attribution. The SKAN solution guide handles overlap only as a subtraction (organic = all SDK installs minus SKAN installs) and never mentions SSOT. Conversion Studio introduces Single Source of Truth and `af_attribution_flag` as the dedup mechanism. Two different answers to "how do these two numbers relate", and both are true at once.
7. Apple Ads flips sides. In the SKAN dashboard Apple Ads installs sit inside organic; in the traditional dashboard they are non-organic. Apple Ads SKAN support stops at version 3, yet postback copies are "Mandatory for Apple Ads".
8. AdAttributionKit is named but never explained. It appears only in the postback copies article (title and one note). The SKAN solution guide and Conversion Studio do not mention it at all.
9. Crowd anonymity has no numbers anywhere in these six files. Both SKAN articles mention it in one sentence each; neither gives tiers or thresholds. The SKAN guide sentence also carries a typo ("to protect user privacy in the eve").
10. "Is primary attribution" in the retargeting guide is described with the same one-liner as "Is retargeting" ("TRUE for retargeting conversions and events"), which does not explain the FALSE (secondary, UA-side) rows that double attribution produces. Needs the linked double-attribution article before teaching the column.
11. Retargeting sample link is mislabelled in the source: the example URL sits under the heading "Retargeting view-through lookback period" but shows `is_retargeting=true&af_reengagement_window=60d` and no view-through parameter.
12. ATT article is old (edited 2023-12-06) and silent on `waitForATTUserAuthorization`; the AAP article (edited 2026-06-11) is where "non-consenting user" consequences are actually spelled out. The ATT article explains status values, AAP explains what data you lose.
13. AAP wording: advertisers under limited data keep device-level identifiers but lose the media source (`pid`, `c`); partners keep campaign aggregates but lose the identifiers. The two "limited" definitions are mirror images, which is easy to teach backwards.
