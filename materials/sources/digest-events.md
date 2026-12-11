# Digest - Events (in-app events, S2S, uninstalls, bulletins)

Source files: local text copies in this folder, pages as read 2026-12-10. Every fact below carries a short verbatim quote from the file. "NOT STATED" means the file read does not say it (it may be on another AppsFlyer page that is not in this set). Hyphens only; where a source title used a long dash it is written here with a hyphen. The Android SDK code for `logEvent` lives in `digest-implementation.md`, section 7.

---

## 1. In-app events - Overview

- Article id: 115005544169 (file `hc-115005544169.txt`)
- URL: https://support.appsflyer.com/hc/en-us/articles/115005544169
- UPDATED: 2026-12-09T14:20:31Z (EDITED: 2026-10-07T08:30:43Z)

Facts

1. What they are. "Record post-install in-app events (such as login, register, or in-app purchase) attributed to media sources and campaigns."
2. They are mandatory for post-install analysis. "The implementation of in-app events is mandatory for all post-install analysis purposes."
3. Structure: event name plus optional event parameters. "An in-app event comprises an event name and can include event parameters."
4. Predefined vs custom; predefined preferred. "Predefined naming allows for smooth mapping of events to partners."
5. `af_revenue` is the revenue parameter. "af_revenue is the default parameter for reporting revenue."
6. It is the only one that registers as revenue. "to register the revenue (including negative revenue) in the AppsFlyer raw and aggregated data, you must use the af_revenue parameter"
7. In-app events are the only revenue source. "In-app events are the only source of revenue data in AppsFlyer."
8. Negative revenue. "all you have to do is append the minus sign (-) to the revenue value that you pass to af_revenue"
9. Format rule. "This means no commas, currency signs, for example, ($), special characters, or text."
10. Precision. "AppsFlyer provides revenue value with up to 5 decimal places of precision."
11. Range. "The range of this value should be -1,000,000 to 1,000,000 in dollars or the equivalent original currency amount."
12. Out-of-range values. "Values outside of this range are included in raw data reports but not in aggregate reports."
13. No automatic deductions. "It does not include any calculations for VAT or app store commissions"
14. `af_currency` default. "If af_currency is missing from the event's parameters, AppsFlyer sends it with the default value \"USD\"."
15. `af_price` is money that is not revenue. "You can use af_price as a monetary parameter that is not counted as revenue (such as in an \"Add to Cart\" event)." (source uses curly quotes around Add to Cart)
16. `af_net_revenue` is additive, a custom key, and drives Net metrics. "af_net_revenue does not replace af_revenue."
17. ROI360 store revenue fills net revenue automatically. "Net revenue equals gross revenue minus app store fees and taxes."
18. Currency conversion path: event currency to USD to app-settings currency. "AppsFlyer normalizes all currencies to USD"
19. Rate source and refresh. "AppsFlyer uses Open Exchange Rates for currency conversion. The exchange rate is updated on an hourly basis."
20. Dashboard currency is the app-settings currency. "the revenue in the dashboard always appears in the currency that you set in the app settings"
21. Worked example: app currency GBP, event 200 EUR. "So €200 becomes $226.85." then "So $226.85 becomes £176.92."
22. Raw data shows both currencies. "the raw data report shows revenue in both app settings currency and in-app event currency"
23. Four ways to send: SDK, S2S API, Receipt validation, Hybrid apps. "AppsFlyer SDK: This is the most common way to send events."
24. Start small. "It is recommended to start with 3-5 events that you can use as KPIs"
25. Attribution of events. "In-app events are attributed to the media source responsible for the install throughout the lifetime of the user."
26. Raw data is premium, and the only place parameter values show. "Note that raw-data reporting is a premium feature."
27. Naming: lowercase alphanumerics recommended; names are case-sensitive in raw data. "af_purchase and af_PURCHASE are two different events in the raw data"
28. Cardinality limit. "There is a cardinality limit of 300 unique events per day."
29. Unique users counting limit. "Unique users are only counted for the first 100 events after they install the app."
30. Name character rules. "Event names cannot begin with these characters: \" = + -" and "Event names cannot contain empty spaces."
31. Event value length. "Event values should not exceed 2,000 characters to avoid being shortened in raw data reports." SDK guidance: "keep it under 1,000 characters"
32. Deduplication exists, 10-second window, SDK only. "an identical in-app event that came from the same appsflyer_id less than 10 seconds beforehand"
33. Identical = same Event name, Event value, App ID, AppsFlyer ID. "S2S in-app events don't get deduplicated." (source uses a curly apostrophe)
34. Offline cache. "The SDK cache can store up to 40 events"
35. Offline events get send time, not action time. "It is not the actual time the event takes place."
36. Multi-item: arrays as a JSON string; recommended `af_order_info` object; alternative `af_content` JSON array. "Keep af_content under 1,000 characters for events that include many items."
37. Multi-item example string: `"{\"af_content_id\": [\"123\",\"988\",\"399\"], \"af_quantity\": [\"2\",\"1\",\"1\"], \"af_price\": [\"25\",\"50\",\"10\"], \"af_revenue\": \"110\", \"af_currency\": \"USD\"}"` "Meta ads would get af_quantity=4"
38. Privacy. "Don't populate in-app event values with restricted data that can directly identify them."
39. Partner-side dedup key. "include a field called \"af_customer_event_id\" within the event_value field" (source uses curly quotes)

NOT STATED in this article
- NOT STATED: any purchase deduplication keyed on `af_order_id` or a transaction ID. The only mechanism described is the 10-second identical-event rule for SDK events.
- NOT STATED: currency code format (the "3 character ISO 4217 code" wording is on the dev hub Android page, see `digest-implementation.md` section 7).
- NOT STATED: maximum event name length, or behaviour of non-English characters in names (dev hub page says 100 characters and "non-English characters supported").
- NOT STATED: a definition of `af_quantity`, `af_order_id`, `af_content_id` beyond their use in examples (definitions are in section 2 below).
- Source inconsistency to flag: the currency example code calls `AppsFlyerLib.getInstance().trackEvent(getApplicationContext() , AFInAppEventType.PURCHASE , eventValue);` - an older method name than the `logEvent` shown on the dev hub.

Changes / dated notes
- `af_net_revenue` and Net metrics sections are present (EDITED 2026-10-07).
- ROI360 pitch added. "with a ROI360 subscription, you get the most accurate and up-to-date cost and revenue data available"
- "For the S2S API, starting July 1, 2021, you must send the OS (operating system) parameter for iOS apps."
- Retention. "Aggregated data might be retained for up to five years."

---

## 2. In-app events - Event structure (predefined names and parameters)

- Article id: 4410481112081 (file `hc-4410481112081.txt`)
- URL: https://support.appsflyer.com/hc/en-us/articles/4410481112081
- UPDATED: 2026-12-09T14:20:27Z (EDITED: 2026-08-12T09:04:04Z)

Facts

1. Scope. "View the list of predefined event names and event parameters to record post-install in-app events"
2. Each event shows partner mapping for Meta ads, Google Ads, TikTok, Snap, X Ads, Amazon Ads, Criteo (and Roku Ads on many). "the event mapping used for Meta ads, Google Ads, TikTok, Snap, X Ads, Amazon Ads, and Criteo"
3. Parameters are free to combine. "You can choose to include any event parameters that meet your business needs."
4. Event values in raw data are premium. "You can see the event parameters in the Event Value column in raw data reports (premium feature)."

Predefined event names found in this article (name - one-line purpose, quoted from the article's Description line)

5. `af_achievement_unlocked` - "Used to record achievement unlocking events"
6. `af_ad_click` - "Used to record ad clicks on ads displayed in the app"
7. `af_ad_view` - "Used to record ad views of ads displayed in the app"
8. `af_add_payment_info` - "Used to record payment info configuration status"
9. `af_add_to_cart` - "Used to record add to cart events of specific items."
10. `af_add_to_wishlist` - "Used to record add to wishlist events of specific items."
11. `af_app_opened` - listed as "App open (af_app_opened)" with only a Roku Ads mapping to SESSION_START; no description line.
12. `af_complete_registration` - "Used to record user registration methods"
13. `af_content_view` - "Used to record content view events."
14. `af_initiated_checkout` - "Used to record checkout events."
15. `af_invite` - "Used to record invite (social) events"
16. `lead` - listed as "Lead (lead)" with only a Roku Ads mapping to LEAD; note it has no `af_` prefix.
17. `af_level_achieved` - "Used to record game level events"
18. `af_list_view` - "Used to record listings view events"
19. `af_login` - "Used to record user login events"
20. `af_opened_from_push_notification` - "Used to record app opens from push notification events"
21. `af_purchase` - "Used to record purchase events (and associate revenue to them)."
22. `af_rate` - "Used to record app/item rating events."
23. `af_re_engage` - "Used to record user re-engagement events"
24. `af_search` - "Used to record search events"
25. `af_share` - "Used to record sharing events"
26. `af_spent_credits` - "Used to record credit spend events."
27. `af_start_trial` - "Used to record the start of a free trial of a product."
28. `af_subscribe` - "Used to record paid subscription purchases."
29. `af_travel_booking` - "Used to record travel booking events (and associate revenue to them)."
30. `af_tutorial_completion` - "Used to record tutorial completions."
31. `af_update` - "Used to record update events."

Confirmation checklist (question 5)
- `af_complete_registration` - CONFIRMED (typical parameter `af_registration_method`; Google Ads `sign_up`).
- `af_add_to_cart` - CONFIRMED (Meta `fb_mobile_add_to_cart`).
- `af_initiated_checkout` - CONFIRMED (Google Ads `begin_checkout`).
- `af_purchase` - CONFIRMED (Meta `fb_mobile_purchase`, Google Ads `in_app_purchase`).
- `af_subscribe` - CONFIRMED (typical parameters `af_revenue`, `af_currency`, `af_subscription_id`).
- `af_start_trial` - CONFIRMED (typical parameters `af_price`, `af_currency`, `af_subscription_id`).
- `af_login` - CONFIRMED (no typical parameters listed).
- `af_first_purchase` - NOT FOUND in any of the 16 files. The eCommerce article defines a CUSTOM event named `first_purchase` (no `af_` prefix), see section 3.
- Also on the dev hub Android constants list but not described in this article: `af_location_coordinates`, `af_customer_segment` (the latter appears here only as a parameter without SRN mapping).

Key parameter definitions

32. `af_revenue`. "Total amount of purchases. af_revenue is counted as revenue in the AppsFlyer platform. It also counts negative revenue, from cancellations or refunds."
33. `af_revenue` format. "The revenue value should not contain comma separators, currency, special characters, or text."
34. `af_price`. "This parameter refers to the individual item price."
35. `af_quantity`. "Description: Number of items"
36. `af_order_id`. "Description: ID of the transaction"
37. `af_content_id`. "Description: ID of the item"
38. `af_content_type`. "Description: Product category"
39. `af_content`. "Title of the content (for example, name of a song or the title and episode of a TV show)"
40. `af_content_list`. "When you use af_content_list, AppsFlyer treats the entire list as a single value."
41. `af_currency`. "Description: Currency code"
42. `af_receipt_id`. "Description: ID of the receipt"
43. `af_validated`. "Description: Validates a purchase"
44. `af_customer_user_id`. "Description: ID of the customer"
45. `af_net_revenue`. "There is no predefined SDK constant for this parameter, so send it as a custom parameter with the key af_net_revenue."
46. `af_projected_revenue`. "The estimated revenue an advertiser expects from a user based on their early interactions"
47. Meta trial revenue quirk. "use the af_price parameter instead of the af_revenue parameter"
48. Snapchat quirk. "When both events are recorded simultaneously, only the af_content_list event is sent to Snapchat."
49. Parameters with no SRN mapping include `af_coupon_code`, `af_param_1` to `af_param_10`, `af_tutorial_id`, `af_virtual_currency_name`, `af_duration_seconds`, `af_lat`, `af_long`, `af_old_version`, `af_new_version`. "predefined event parameters that do not include SRN mapping"

NOT STATED in this article
- NOT STATED: event name length or character limits (see section 1 and the dev hub page).
- NOT STATED: an ISO format for `af_currency` (only "Currency code" and a link to supported currency symbols).
- NOT STATED: that `af_order_id` is used for deduplication.
- NOT STATED: descriptions for `af_app_opened` and `lead`.

Changes / dated notes
- Roku Ads mapping rows and Amazon Ads column are present (as read 2026-12-10).
- `af_net_revenue` parameter entry with ROI360 store revenue note: "Net = Gross - store fees - taxes".
- Subscription and trial events point to "Purchase and subscription validation".

---

## 3. Recommended eCommerce app events

- Article id: 360019347957 (file `hc-360019347957.txt`)
- URL: https://support.appsflyer.com/hc/en-us/articles/360019347957
- UPDATED: 2026-11-10T19:07:36Z (EDITED: 2025-12-02T11:55:23Z)

Facts

1. Typical events for the vertical. "The typical events that we suggest recording are search, purchase, adding to cart, and adding to wishlist."
2. What they answer. "How many buyers are recurring buyers and how many are just one-time buyers"
3. Tooling. "To streamline the implementation process, use our In-app event generator."
4. `af_complete_registration`: trigger and parameter. "When the user completes the signup process" with `af_registration_method` example "Email, Meta ads"
5. `af_login`: trigger; no parameters needed. "Can be sent without any additional parameters"
6. `af_login` purpose. "Understand the retention of your registered users"
7. `af_search`: trigger options and parameters `af_search_string`, `af_content_list`. "When the user lands on the search results page"
8. `af_content_view`: trigger and parameters `af_price`, `af_content`, `af_content_id`, `af_content_type`, `af_currency`. "When the user views a specific product details page"
9. `af_list_view`: parameters `af_content_type`, `af_content_list`. "When the user views a specific list"
10. `af_add_to_wishlist`: parameters `af_price`, `af_content_id`, `af_content_type`, `af_currency`. "When the user adds items to their wishlist"
11. `af_add_to_cart`: parameters `af_price`, `af_content`, `af_content_id`, `af_content_type`, `af_currency`, `af_quantity`. "When the user adds a product to the cart"
12. `af_quantity` on add to cart. "How many items of the same product were added to the cart"
13. `af_initiated_checkout`: trigger. "When the user initiates the checkout but didn't yet complete the checkout"
14. `af_initiated_checkout` uses `af_price` as cart total, not revenue. "Total price in the cart"
15. `af_purchase`: trigger. "When the user lands on the thank you page after a successful purchase"
16. `af_purchase` parameters: `af_revenue`, `af_price`, `af_content`, `af_content_id`, `af_content_type`, `af_currency`, `af_quantity`, `af_order_id`, `af_receipt_id`. "ID of the order that is generated after the purchase"
17. `af_revenue` on purchase is described as an estimate. "Estimated revenue from the purchase" (example 1205.99)
18. `af_price` on purchase. "Overall purchase sum" (example 4000)
19. `af_receipt_id` use. "Required parameter for CRITEO and Google Ad Words for purchase validation"
20. Meta dynamic ads need `af_content`, `af_content_id`, `af_content_type`. "Required parameter for Meta ads dynamic ads"
21. Meta `fb_content_type` values. "the only supported values are product or product_group"
22. `af_content` content. "International Article Number (EAN) when applicable, or other product or content identifier"
23. Custom event `first_purchase` (not predefined, no `af_` prefix). "When the user completes their first purchase"
24. `first_purchase` purpose. "How long it takes a new buyer to purchase"
25. Custom event `remove_from_cart` with `af_content_id`, `af_content_type`. "When the user removes an item from the cart"
26. Flexibility. "in-app events can include any event parameters that meet your business needs"
27. Currency examples used: THB, USD, GBP, AUD. "Currency code" (example AUD)

NOT STATED in this article
- NOT STATED: `af_first_purchase` (the event is the custom `first_purchase`).
- NOT STATED: how to stop `first_purchase` and `af_purchase` double counting revenue when both carry `af_revenue` for the same order.
- NOT STATED: any deduplication rule for repeated purchase events.
- NOT STATED: code samples in the saved text (the article says they exist for iOS, Android, Unity, but the text copy holds only the tables).

Changes / dated notes
- Wording inconsistency inside the page: "Google Ad Words for purchase validation" under Purchase vs "Google AdWords retargeting integration" under First purchase.
- No dated changes in the body (EDITED 2025-12-02).

---

## 4. Server-to-server events API for mobile (S2S-mobile)

- Article id: 207034486 (file `hc-207034486.txt`)
- URL: https://support.appsflyer.com/hc/en-us/articles/207034486
- UPDATED: 2026-12-09T14:21:06Z (EDITED: 2026-08-14T16:22:42Z)

Facts

1. Purpose. "Send events from your servers to AppsFlyer to measure mobile events that occur outside the app."
2. Example use. "a user renews their subscription using your web interface"
3. Where S2S events appear. "available across the platform, including dashboards, raw data, and analytics"
4. AppsFlyer ID is mandatory and drives attribution. "The AppsFlyer ID is mandatory and is used to attribute events."
5. When it is created. "It is generated when a user first installs the mobile app."
6. Get it from the SDK: Android `getAppsFlyerUID`, iOS `getAppsFlyerUID`, Unity `getAppsFlyerId`, React Native `getAppsFlyerUID`. "From the mobile device by calling the AppsFlyer SDK API:"
7. Or from the platform. "Pull API, Push API, Export raw data installation"
8. CUID mapping flow. "Set customer user ID when the user installs the app."
9. Raw data holds both IDs. "AppsFlyer raw data reports contain the CUID and AppsFlyer ID."
10. No `eventTime`: arrival time is used. "the event time is set to the HTTP message arrival time"
11. Lateness rule: cut-off 02:00 UTC the next day. "they must be reported either on the day of the event, or the following day until 02:00 UTC"
12. Late arrivals. "arriving after 02:00 UTC, are stamped with the arrival time (the time of the API call)"
13. Future `eventTime`, same calendar day: kept. "the event is timestamped with the eventTime value"
14. Future `eventTime`, next calendar day: arrival time. "If the reported eventTime is on the next calendar day, the event is timestamped with the arrival time."
15. Invalid `eventTime`. "Events with invalid eventTime Value are stamped with the HTTP message arrival time."
16. Worked example: eventTime Monday 21:00; arrives Tuesday 01:00 keeps Monday 21:00; arrives Wednesday 09:00 becomes Wednesday 09:00. "Arrived after close-of-business. Time is set to arrival time."
17. Negative revenue allowed. "The parameter af_revenue can have negative values to record this."
18. `af_quantity` is not used by AppsFlyer. "AppsFlyer doesn't make use of af_quantity."
19. `ua` and `ip` must be sent explicitly for Meta web. "the payload must include the ua (User Agent) and ip (IP address) parameters"
20. Incrementality needs an advertising ID. "S2S events must include the advertising ID in their payload (IDFA for iOS, GAID for Android)"
21. One event per request. "S2S events don't support multi-events in one S2S request."
22. Revenue missing? Stringify eventValue: `"{\"af_revenue\":\"6\" ,\"af_content_type\":\"wallets\"}"` "If it is not stringified, then the event value is not processed correctly and revenue is not recorded."
23. Valid and illegal revenue values. "Example valid values are: 123, -123.45, 123.456" / "Example Illegal values: 1,234.56, 1,234"
24. Fields never populated for S2S: WIFI, Operator, Language, Device Model, Device Category, App Version (use `app_version_name`), App Name. "populated exclusively with the values sent in the S2S call"
25. Too-early events turn organic. "which generally takes 20-30 seconds or more, they may be marked as unattributed organic events"
26. Recommended fix. "introducing a short delay before reporting S2S in-app events that occur immediately after the install"
27. Scaling. "Start with 10K transactions per second (TPS) and scale gradually, based on 1-minute minimum intervals."
28. Dashboard date trap. "the date range relates to the app install date (LTV) and not to the event date"
29. iOS `os` parameter. "For iOS apps, starting iOS 14, you must send the os (operating system) parameter."
30. Organic vs non-organic S2S raw data differ. "Organic installs don't have data related to campaign, media source, attributed touch type, and install time."

NOT STATED in this article
- NOT STATED: the endpoint URL and the auth header (both are in the dev reference, section 5, and the bulletin, section 8).
- NOT STATED: response codes.
- NOT STATED: the `eventTime` string format (dev reference has it).
- NOT STATED: whether S2S is a premium feature.
- Note: S2S events are not deduplicated; that statement is in the Overview article (section 1, fact 33), not here.

Changes / dated notes
- "For iOS apps, starting iOS 14, you must send the os (operating system) parameter."
- The saved text ends with a stray "Tablets / Smart Banners" trait row that looks like leftover hidden markup from another article; do not teach it as S2S content.

---

## 5. Send Event - S2S events API (api3) reference - dev hub

- Dev slug: s2s-events-api3-post (file `dev-s2s-events-api3-post.txt`)
- URL: https://dev.appsflyer.com/hc/reference/s2s-events-api3-post
- UPDATED: no ISO date in file; page footer says "Updated 6 months ago" (as read 2026-12-10)

Facts

1. Method and endpoint: `post https://api3.appsflyer.com/inappevent/{app_id}` "Use this API to send mobile events that occur outside the app from your servers to AppsFlyer."
2. Payload size. "JSON payload limitation JSON payload size: up to 1KB"
3. Transport. "This API requires TLS v1.2 or higher"
4. `app_id` path param, required. "Insert it excatly as it appears on the dashboard." (typo is in the source)
5. iOS app id must carry the `id` prefix or the event silently drops. "the request returns a 200 OK status but doesn't record the event"
6. Android app id. "Use the app package name as it appears in the Google Play Store."
7. `appsflyer_id` string, required, pattern `\d{13}-\d{19}`. "A unique identifier, generated by AppsFlyer, when the app launches for the first time."
8. `eventName` string, required. "Ensure that the event names are aligned with the marketer's requirements."
9. `eventValue` json, required; object recommended, stringified also accepted. Examples as shown: `{"af_revenue": "6"}` and `"{\"af_revenue\":\"6\"}"` "Send eventValue as a JSON object (recommended). A stringified JSON string is also supported."
10. Empty value: `"eventValue":""` "If you send an event without a value then send: \"eventValue\":\"\""
11. Revenue in eventValue. "For af_revenue a decimal point can be used. Negative values should be preceded by a -"
12. `eventTime` date-time, optional, UTC. "Format: string yyyy-mm-dd hh:mm:ss.sss the time needs to be in UTC timezone."
13. `eventTime` default. "If no eventTime is sent, the time is set to the HTTP message arrival time."
14. `eventCurrency` string enum of 3-letter codes. "Show 179 enum values"
15. `customer_user_id` string, optional. "Customer user ID, a unique user identifier set by the app owner."
16. `ip` string, length <= 16, IPv4 pattern. "If sent, the IP address is used to populate geo fields."
17. `ip` omitted. "AppsFlyer populates the geo fields using the values from the install attribution event. The IP address isn't populated."
18. Android IDs listed: `advertising_id`, `oaid`, `amazon_aid`, `imei`. "Where available populate with the device GAID (advertising ID)."
19. `advertising_id` matters for SRN postbacks. "If not provided and Advanced Privacy is not enabled, postbacks may be skipped."
20. No device ID sent: enrichment attempt from the install. "Identifier enrichment doesn't apply for IDFV"
21. Hashed identity fields, all SHA-256: `email_hashed`, `phone_number_hashed`, `phone_number_e164_hashed`, `first_name_hashed`, `last_name_hashed`; plus `fb_login_id`. "The user's email address, hashed using SHA-256."
22. `os` is effectively required. "To enable correct data processing you must send this parameter."
23. `os` missing on iOS. "we regard the data as having come from a device running iOS 14.5"
24. `bundleIdentifier`. "Best practice - Always populate this parameter."
25. `sharing_filter`: `all` or an array of partner ids. "The sharing filter blocks the sharing of S2S events via postbacks/API with integrated partners"
26. `aie` boolean for Android (all versions) or iOS before 14; iOS 14.5+ uses `att`. "true: if the user agreed to share the advertiser ID."
27. Other body fields: `app_version_name`, `app_store`, `ua`, `custom_data`, `app_type` (`app_clip`), `consent_data`, `app_set_id`, `custom_dimension`. "Reserved for AppsFlyer future use" (for `custom_dimension`)
28. 200 is not proof of recording. "you can get an OK response even though the event may not completely record in AppsFlyer"
29. 400 messages: "Failed to Authenticate", "appsflyer_id is a mandatory field", "Bad request", "Payload is missing or failed to parse", app_id mismatch. "Make sure to send one event per request."
30. 401. "Unauthorized | When the key provided in the authentication header is not the <S2S_key> for this app"
31. 403. "Forbidden | \"Zero Package\" does not accept attribution events"
32. 500. "Internal Server Error | Verify that the JSON is valid and formatted correctly"
33. Response list on the page: "200 - Success400 - Authentication Failed400 - Missing appsflyer id400 - Bad request400 - Parsing Failed401 - Unauthorized403 - Forbidden500 - Internal Server Error"

NOT STATED on this page (in the saved text)
- NOT STATED: the literal auth header name. The text only says "the key provided in the authentication header" and shows "Credentials / Header" with the value not rendered. The bulletin (section 8) calls it the "Authorization Header" and says to use the S2S key.
- NOT STATED: the iOS identifier field names. The page has an "Android IdsiOS Ids" tab and only the Android tab's fields were captured; `idfa` and `idfv` do not appear as body fields in this file.
- NOT STATED: a sample full request body or curl.
- NOT STATED: rate limits (scaling guidance is in the help article, section 4).
- NOT STATED: the api2 endpoint. The navigation only shows a separate "[Legacy] Server-to-server events API (for mobile)" entry.

Changes / dated notes
- "Starting July 1, 2021, for iOS apps, if you don't send this parameter we regard the data as having come from a device running iOS 14.5."
- Navigation lists this API as current and a separate "[Legacy]" S2S entry.

---

## 6. Measure uninstalls

- Article id: 4408933557137 (file `hc-4408933557137.txt`)
- URL: https://support.appsflyer.com/hc/en-us/articles/4408933557137
- UPDATED: 2026-12-09T14:17:18Z (EDITED: 2026-08-14T15:06:29Z)

Facts

1. Mechanism, step 1. "AppsFlyer sends a daily API request to Firebase Cloud Messaging (FCM) and Apple Push Notification Services (APNS)."
2. Mechanism, step 2: silent push. "FCM and APNS then send a silent push notification to verify if an app is still installed on a given device."
3. When an uninstall is recorded. "the response indicates that the app was uninstalled (FCM and APNS) or no user activity was recorded for the past 270 days (FCM only)"
4. Attribution of the uninstall. "AppsFlyer attributes the uninstall to the media source that originally brought the user."
5. Silent push use is limited. "solely to measure uninstalls or identify inactive users and does not use them for any other purposes"
6. Where the metric shows. "Uninstall metrics are available in the Unified dashboard and the user acquisition view."
7. Android setup owners: marketer connects FCM and configures; Android developer integrates the SDK. "Connect Firebase Cloud Messaging (FCM) to AppsFlyer | Marketer"
8. Android FCM HTTP V1: copy the Project ID, enable "Firebase Cloud Messaging API (V1)", create a custom role. "ID: Enter af_uninstalls."
9. Permission needed. "Select the cloudmessaging.messages.create permission."
10. Principal to grant. "enter af-uninstalls-tracking@af-uninstalls-tracking.iam.gserviceaccount.com"
11. AppsFlyer side, Android: Settings > App Settings > Uninstall measurement > HTTP V1 > project ID > Test connection. "Select HTTP V1, and enter the project ID you prepared earlier."
12. iOS setup: developer generates a P12 certificate; marketer uploads it. "Click the upload icon, and select the P12 file."
13. iOS validate step. "Click Validate to send the certificate to AppsFlyer for verification."
14. Android timing. "An uninstall event is registered within 24 hours, but if the app is reinstalled during this time, an event isn't recorded."
15. Android display delay. "Uninstall events take up to 48 hours to display in raw-data reports and in the AppsFlyer dashboard"
16. iOS delay. "the time it takes uninstalls to appear on the dashboard is a minimum of 9 days"
17. iOS example timeline. "Day 12: Apple Push Notification Service reports app removal 8 days after the uninstall." then "Day 13: Uninstall data appears in the AppsFlyer dashboard and raw data."
18. Aggregation cadence. "AppsFlyer updates and aggregates metrics for uninstalls every 24 hours."
19. iOS test builds. "make sure you are using the sandbox environment"
20. Event name for partners: `af_uninstall`. "To share uninstall data with an ad network requires mapping the af_uninstall event to a partner."
21. Not real time, and time is detection time. "The event time that is reported represents the time that AppsFlyer determined the app was uninstalled, and not the actual uninstall itself."
22. Raw data report name. "retrieve a list of uninstalled users from the Uninstalls report"
23. Not in in-app event postback reports. "Uninstall events are not included in in-app event postback reports."
24. Must be on at install time. "Installs occurring when Enable uninstall measurement is off aren't reported."
25. Default state once credentials exist. "If a P12 certificate is provided and validated, app uninstall measurement is enabled by default."
26. CUID. "CUID isn't sent in uninstall postbacks."
27. Privacy use: exclusion lists for retargeting via raw data or Audiences. "you might need to exclude users that uninstalled your app from retargeting campaigns"
28. Android testable app states: Play Store, pending, direct download, alternative stores. "Pending (not listed in the Google Play Store)"
29. Legacy SDK floor. "Uninstall measurement using Firebase Messaging is supported by Android SDK V4.7.0+."

NOT STATED in this article
- NOT STATED: a numeric accuracy rate or an explicit list of cases where uninstalls are missed (for example push disabled). The caveats given are timing, the reinstall-within-24-hours case, the 270-day inactivity rule and the detection-time timestamp.
- NOT STATED: the SDK method names the developer calls to register the push token.
- NOT STATED: whether uninstall measurement is premium.
- NOT STATED: iOS token-based (.p8) auth; only the P12 certificate is described.

Changes / dated notes
- "HTTP legacy API were deprecated by Firebase on June 20, 2023, and will be removed on June 21st, 2024."
- The "Turning off" section still says "If a Firebase/GCM Server Key is provided", wording from the legacy flow.

---

## 7. Bulletin: Legacy Receipt validation is deprecated

- Article id: 42133487071121 (file `hc-42133487071121.txt`)
- URL: https://support.appsflyer.com/hc/en-us/articles/42133487071121
- UPDATED: 2026-12-09T14:47:59Z (EDITED: 2026-06-23T07:35:42Z)

Facts

1. Sunset. "On September 7, 2026, AppsFlyer will stop supporting the legacy Receipt validation backend service."
2. Effect on the legacy method `validateAndLogInAppPurchase`. "will receive no validation response, and af_purchase events validated and logged by that method will no longer be recorded in AppsFlyer"
3. Applies regardless of SDK version. "Any call to the legacy validateAndLogInAppPurchase method returns no validation response, regardless of SDK version."
4. Removed from the SDK. "the legacy method will be removed from the SDK starting from AppsFlyer SDK v7.0.0"
5. Free alternative. "Receipt validation, a free solution that validates purchases with the app stores using the new validateAndLogInAppPurchase (v2) SDK method."
6. Premium alternative. "ROI360 Store Revenue, a premium revenue measurement solution that includes refund tracking, full subscription lifecycle visibility, and net revenue calculation."
7. Dates. "Update date: June 17, 2026" / "Full sunset date: September 7, 2026"
8. Onboarding required. "the new Receipt validation only works after the product type and store credentials are configured in AppsFlyer"
9. Revenue source changes to store gross. "The new Receipt validation records the gross revenue returned by the store, not the value you pass in the SDK call."
10. Price and currency no longer passed. "the new validateAndLogInAppPurchase does not accept price or currency in the SDK call"
11. Custom `af_revenue` is kept but unused. "lands in the event's custom_data object but is not used for dashboards or postbacks"
12. New mandatory parameter. "New mandatory parameter: PurchaseType." Values: "Set it to one-time or subscription based on the transaction type."
13. Legacy signatures. "Android: license key, JSON payload, price, currency" / "iOS: product ID, price, currency, transaction ID"
14. Spotting legacy use in raw data. "Look for af_purchase events with event_source: SDK and is_receipt_validated: true."
15. New event names: one-time `af_purchase`; trial `af_ars_trial_started`; subscription `af_ars_subscription_started`; sandbox `af_purchase_sandbox_sdk`; sandbox subscription or trial `af_ars_sandbox_sdk`. "Legacy produced a single af_purchase event for all transaction types."
16. Full lifecycle is ROI360 only. "Full subscription lifecycle events (renewals, cancellations, refunds, upgrades) are only available in ROI360 Store Revenue."
17. Skipping validation is allowed with `logEvent`. "You can report in-app purchase events with the standard logEvent API."
18. What is lost without validation: the `af_validated` flag. "set to true when AppsFlyer successfully verifies the purchase with the store, false when it fails"
19. Unvalidated revenue goes out as-is. "any af_revenue you pass is recorded and sent to networks as-is, with no confirmation that the purchase actually occurred"
20. Parallel running until sunset. "The two products run in parallel until September 7, 2026."
21. Switching later needs no app release. "Both products use the same validateAndLogInAppPurchase (v2) SDK method"
22. ROI360 extra setup. "App Store server notifications for iOS, Google Play RTDN for Android"
23. Optional Purchase Connector. "integrate the Purchase Connector SDK component. That's an app update, but it's optional."
24. Store outage behaviour differs. "Receipt validation: the SDK callback returns an error code." vs "ROI360 Store Revenue: AppsFlyer retries validation automatically"
25. Net revenue only in ROI360. "It records both gross and net (gross minus store fees and taxes)."
26. Error string and fix path. "Purchase validation is not enabled for this app in AppsFlyer" - fix at "Settings > ROI360 > Revenue settings > Purchases & subscriptions".
27. Sandbox vs production. "af_purchase is logged only for production transactions."
28. Tell partners. "Make sure to inform your UA partners before rolling out the migration"

NOT STATED in this bulletin
- NOT STATED: the exact v2 method signature or code for Android or iOS.
- NOT STATED: pricing of ROI360.
- NOT STATED: any confirmation that the sunset actually happened on the date. The bulletin text is still written in the future tense although the read date (2026-12-10) is after September 7, 2026.

Changes / dated notes
- Update date June 17, 2026; full sunset September 7, 2026; legacy method removed from SDK v7.0.0 onward.
- Teaching consequence as of the read date: receipt validation status = legacy is past its stated sunset; current options are Receipt validation (free, v2 method) or ROI360 Store Revenue (premium).

---

## 8. Bulletin: Upgrading the AppsFlyer S2S API

- Article id: 20509378973457 (file `hc-20509378973457.txt`)
- URL: https://support.appsflyer.com/hc/en-us/articles/20509378973457
- UPDATED: 2026-12-09T14:49:27Z (EDITED: 2024-04-14T07:07:17Z)

Facts

1. Why. "To provide a more secure experience for API usage and to reduce fraud"
2. What changed. "AppsFlyer has upgraded its server-to-server (S2S) API for in-app events"
3. Status of the old endpoint. "The existing endpoint will be deprecated in the future and we recommend to start planning the switch."
4. Effective date. "December 12, 2023"
5. Old URL: `https://api2.appsflyer.com/inappevent` "From https://api2.appsflyer.com/inappevent"
6. New URL: `https://api3.appsflyer.com/inappevent` "To https://api3.appsflyer.com/inappevent"
7. Auth change. "Update the Authorization Header: Replace the Dev key with the new S2S key."
8. Who can do it. "Only an admin can update the new S2S API."
9. Who must do it. "Only advertisers must update the new S2S API for in-app events."
10. Partners that send on your behalf. "contact them to learn how to update the integration" (named: Segment, Tealium, Amplitude, mParticle, RevenueCat)
11. Test first. "sending a number of test in-app events to the new endpoint and making sure no error is returned"
12. Old endpoint gets blocked per app after migration. "AppsFlyer will block the old API endpoint for these apps so any fraud calls will be blocked"
13. Third-party tech partners. "AppsFlyer is working on a solution for third-party tech partners that send data on your behalf."
14. Fraud concerns route. "please turn to your CSM or AppsFlyer support. Make sure to include the relevant app IDs."

NOT STATED in this bulletin
- NOT STATED: a shutdown date for api2 (only "will be deprecated in the future").
- NOT STATED: where the S2S key is generated (pointer only: "Learn more about S2S and API tokens").
- NOT STATED: any payload/field changes between api2 and api3.
- NOT STATED: the literal header name beyond "Authorization Header".

Changes / dated notes
- Effective December 12, 2023; article last edited 2024-04-14. The api3 dev reference (section 5) is the current page and lists the older API under "[Legacy]".
