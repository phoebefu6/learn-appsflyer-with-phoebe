# Digest - Implementation (OneLink, CUID, testing, test devices, SDK and deep-link dev pages)

Source files: local text copies in this folder, pages as read 2026-12-10. Every fact below carries a short verbatim quote from the file. "NOT STATED" means the file read does not say it (it may be on another AppsFlyer page that is not in this set). Hyphens only; where a source title used a long dash it is written here with a hyphen.

---

## 1. Create deep linking and redirection links for your campaigns with OneLink

- Article id: 208874366 (file `hc-208874366.txt`)
- URL: https://support.appsflyer.com/hc/en-us/articles/208874366
- UPDATED: 2026-12-09T14:40:21Z (EDITED: 2026-11-02T14:41:26Z)

Facts

1. What a OneLink link does: one link that routes by device to store, web URL or app, and attributes the user. "Users who click the link are redirected to the correct app store, web URL, or into the app"
2. A link is always built on a OneLink template (prerequisite). "A OneLink template on which to base your links."
3. NOT STATED: a definition of what a OneLink template is or how to create one. This article only uses the template as a prerequisite and says link redirection settings can come "from the OneLink template".
4. Link anatomy (domain + template ID) is shown only via examples. "your OneLink template URL (domain + template ID. For example: yourbrand.onelink.me/GrbZ)"
5. Example long link with query parameters: `https://onelink-sample-app.onelink.me/H5hv?pid=Email&c=fruit_of_the_month&deep_link_value=apples...` "https://onelink-sample-app.onelink.me/H5hv?pid=Email&c=fruit_of_the_month&deep_link_value=apples..."
6. Who is needed: marketer only for store/web/app-home redirection; marketer plus developers for deep linking. "To add deep linking and deferred deep linking functionality to links, both a marketer and Android/iOS developers are required."
7. Time required. "30 minutes for most links, but approximately 3 hours for links that require deep linking or deferred deep linking functionality."
8. Without the SDK a link still redirects but nothing is measured. "it will not be possible to measure installs in your dashboard, deep link, or deferred deep link"
9. `pid` = media source. "The media source is included in your link as the pid parameter value."
10. Reserved SRN names are blocked as `pid` on owned media. "AppsFlyer blocks attribution links that use reserved SRN names as PID values in owned media sources, such as email and SMS."
11. UI path: Engage > OneLink management > select template > Add link manually > choose experience > media source > General settings > Deep linking and redirection > Additional parameters > Generate link. "Click Add link manually."
12. Seven experiences: Social-to-app, App-to-app, QR-to-app, Email-to-app, Text-to-app, Referral-to-app, Custom link. "For user journeys that don't fit one of the experiences mentioned above, you can create a OneLink custom link."
13. QR codes: QR-to-app is an experience, and Get URL offers a QR code for testing. "Scan the QR code with your phone camera or QR scanner app."
14. Retargeting toggle on the link is needed to see re-engagements; otherwise existing-user clicks count as plain sessions. "their re-engagements are recorded as regular sessions"
15. Retargeting must also be enabled at app level (Settings > App Settings > Attribution > Re-engagement attribution). "For retargeting to work, you also need to enable retargeting for the app."
16. `af_inactivity_window` ignores recently active users for retargeting. "This adds the parameter af_inactivity_window=[number of days] to your link"
17. `af_reengagement_window`: days 1-90, hours up to 23, or lifetime. "You can set the value in days (1-90), hours (up to 23), or even lifetime."
18. Short URL ID: default 8 characters, max 50, letters and numbers. "The URL ID must be maximum 50 characters and can be a combination of letters and numbers. By default, it is 8 characters."
19. Deep linking vs deferred deep linking definitions. "Deferred deep linking means you give new users a similar deep linking experience as existing users."
20. `deep_link_value` names the in-app content; developers implement the behaviour. "The deep_link_value is the value name for the specific in-app content that users will be directed to."
21. Extra deep link parameters `deep_link_sub1` (UI field "Additional deep link value") and `deep_link_sub2-10` (Additional parameters). "You can add further deep link parameters (deep_link_sub2-10) in the Additional parameters section."
22. UDL considerations given to marketers. "Requires SDK V6.1 or later." and "Click lookback window can be up to 15 minutes."
23. Additional parameters are named by label, not by key. "such as Campaign, Ad set name, Ad name, Channel, your own custom parameters, or 1-5 subscriber parameters"
24. Desktop redirect uses `af_web_dp`, and such desktop clicks are not counted. "When the link contains af_web_dp, AppsFlyer does not register a click when it comes from a desktop."
25. `af_dp` is the URI scheme link parameter (mentioned once, for Chrome on iOS). "a OneLink link which contains a URI scheme link (af_dp parameter) in Chrome on iOS, a pop-up is displayed"
26. `af_force_deeplink=true` forces app open in social apps; auto-enabled for some. "This parameter is automatically enabled for Kakaotalk, Naver, Naver-Blog, Chrome, Weibo, and X (formerly Twitter)."
27. OG preview parameters: `af_og_title` (up to 40 characters), `af_og_description` (up to 300 characters), `af_og_image`. "af_og_title (up to 40 characters)"
28. Long vs short: the social app landing page works only with short URLs; impression URLs need the long URL. "The social app landing page only supports OneLink short URL." / "A working OneLink long URL. Short URLs are not supported."
29. Impression URL: replace the subdomain with `impressions`; default view-through lookback 1 day, override with `af_viewthrough_lookback`. "https://impressions.onelink.me/j7rN?pid=email&c=Spring&af_viewthrough_lookback=1d"
30. Limits: URL length 2000 characters; link name and media source 150 characters; 120,000 links per account; AI Assistant/MCP 10 links per day. "The maximum number of OneLink links you can create in AppsFlyer is 120,000 per account."
31. Agencies and ad networks cannot use OneLink. "Agencies can't use OneLink templates or links. They're for custom/owned media sources only."
32. HTML gotcha: no `target="_blank"`. "Make sure that the a tag doesn't include the target attribute."
33. Testing needs a real tap on a device; do not paste into iOS Notes or the browser bar. "Javascript or 301/302 redirects can't trigger Universal Links and Android App Links."
34. iOS Private Relay can break deferred deep linking; two fixes: App Clip-based (recommended, SDK V6.4.0+) or clipboard-based with `af_cp_lp=true` (iOS SDK V6+, no attribution help). "Note: This solution does not help with attribution."

NOT STATED in this article
- NOT STATED: the parameter keys `af_adset`, `af_ad`, `af_channel`, `af_sub1`-`af_sub5` (only the labels "Ad set name, Ad name, Channel ... 1-5 subscriber parameters" appear).
- NOT STATED: `is_retargeting` as a key on OneLink (the article only describes the Retargeting toggle; `is_retargeting=true` appears in the Testing article, section 3 below).
- NOT STATED: `af_ios_url`, `af_android_url` (only "The custom Android and iOS URLs redirect new users to the landing page you specify").
- NOT STATED: `af_click_lookback`, `af_xp`.
- NOT STATED: `c` is never defined in words; it appears only in example URLs next to "campaign name".
- NOT STATED: any premium/paid-tier statement for OneLink.

Changes / dated notes
- New section on creating links from the AI Assistant or an AI tool connected to the AppsFlyer MCP, with a limit. "Limit: Up to 10 links per day per account, shared between the AI Assistant and the MCP."
- "iOS Universal Links are now supported in Meta ads." A social app landing page is no longer required for Meta paid ads that support universal links.
- Android social apps WebView: store redirection in Facebook above v420, Instagram, Facebook Messenger, Snapchat needs one extra landing page button (added automatically).
- iOS 15 Private Relay note as above.

---

## 2. Customer User ID field (CUID)

- Article id: 207032016 (file `hc-207032016.txt`)
- URL: https://support.appsflyer.com/hc/en-us/articles/207032016
- UPDATED: 2026-11-24T01:41:12Z (EDITED: 2026-11-23T08:27:10Z)

Facts

1. Definition. "The Customer User ID (CUID) is a unique user identifier."
2. Who sets it and when. "The app owner usually generates and sets it at the time of user registration."
3. Purpose: join one user across devices, media sources, channels. "The CUID enables you to group events of the same user across different devices, media sources, or channels."
4. General timing rule. "It's recommended to set the CUID as early as possible in the SDK initialization flow"
5. Android API name: `setCustomerUserID` (the article also spells it `setCustomerUserId` further down; both spellings appear). "Once the CUID is available, you can set it by calling setCustomerUserID."
6. Events before the CUID is set do not carry it. "You can only associate the CUID with in-app events occurring after you set it."
7. Install event misses the CUID if start runs first. "the install event will not carry the CUID when you call start before setCustomerUserID"
8. To attach CUID to the install: set before start. "If you need to associate the install event to the CUID, we recommend setting it before calling start."
9. Risk of setting before start. "setting the CUID before start may block the SDK from sending the install event and thus prevent the attribution from happening"
10. Android, SDK started in Application class: use `waitForCustomerUserId`. "This method puts the SDK in waiting mode until the CUID is set."
11. Failure mode of waiting mode. "the SDK will remain in waiting mode and will not send any events"
12. Android, SDK started in an Activity: no delay needed. "Simply call setCustomerUserId before calling start."
13. iOS API name: `customerUserId` (the article calls it a method). "Use the customerUserId method to set the CUID."
14. iOS before start: CUID on install and later events. "the SDK associates the CUID with the install and the following in-app events"
15. iOS after start: only later events. "the SDK only associates the CUID with events recorded after you set it"
16. React Native API name: `setCustomerUserId`. "Refer your developer to setCustomerUserId API reference in the Dev Hub."
17. Privacy: no directly identifying content. "you must not design the CUID to contain information that directly identifies the user"
18. Named examples of banned content. "This includes social security or national identification numbers."
19. Email or phone must be hashed. "you must hash it before sending it to AppsFlyer"
20. Hard rule. "Never send unhashed CUIDs containing personal data to AppsFlyer."
21. Cross-device example use case. "In-app purchases made by the same user in the same app across multiple devices (phone, tablet, TV, desktop) can be combined into a single view."

NOT STATED in this article
- NOT STATED: the raw-data field/column name for the CUID (the article only points to "User journey reports (for more about the CUID in raw data reports)"). Related names seen elsewhere in this source set: S2S body field `customer_user_id` (dev reference) and event parameter `af_customer_user_id` (event structure article).
- NOT STATED: any length limit or allowed-character rule for the CUID.
- NOT STATED: which hash algorithm to use for the CUID (SHA-256 is named only for the separate S2S hashed fields).
- NOT STATED: Unity method name (link only).

Changes / dated notes
- None dated in the body. The page now includes a Web pointer: "see Set customer user ID in Integrate AppsFlyer Web SDK".

---

## 3. Testing the SDK integration for marketers

- Article id: 360001559405 (file `hc-360001559405.txt`)
- URL: https://support.appsflyer.com/hc/en-us/articles/360001559405
- UPDATED: 2026-12-09T14:22:10Z (EDITED: 2026-08-13T12:49:29Z)

Facts

1. Two marketer methods: the SDK Integration Tests page, or attribution links. "Marketers can choose between two testing methods"
2. What the page shows. "view real-time live events, such as installs, ad revenue, and in-app events, as they occur in your app"
3. The page offers three tests: View live events, Test non-organic installs, Test deep links (retargeting). "The SDK Integration Tests page provides the following three tests:"
4. Live event viewer replaces an older tool. "The live event viewer replaces the legacy in-app event testing tool."
5. Hard requirement: a device ID must be collected. "The SDK integration test page works only in apps where the SDK collects a device ID."
6. iOS needs ATT consent for IDFA; Android GAID should be verified. "Make sure the user has granted App Tracking Transparency (ATT) permissions so that the IDFA can be collected."
7. Prepare: device without the app, then register it. "Prepare a device (Android or iOS) that does not have the app installed."
8. Location: Settings > SDK Integration Tests > Live Events. "In AppsFlyer, from the side menu, select Settings > SDK Integration Tests."
9. Live Events Viewer also shows S2S events if they carry the test device's ID. "Make sure the S2S events include the device identifier (IDFA for iOS, GAID for Android) of the registered test device."
10. Reasons a non-organic test fails include unregistered IDFA, IDFV not registered when more than one of your apps is on the device, an organic install, or a build without the SDK. "The test was performed on a version of the app that does not include the SDK."
11. Deep link (retargeting) test prerequisites. "Launch the test app at least 3 times."
12. Attribution link templates, Android: `https://app.appsflyer.com/<app_id>?pid=Test&c=Test&advertising_id=<GAID>` "Androidhttps://app.appsflyer.com/<app_id>?pid=Test&c=Test&advertising_id=<GAID>"
13. iOS templates: `https://app.appsflyer.com/<app_id>?pid=Test&c=Test&idfa=<IDFA>` and `https://app.appsflyer.com/<app_id>?pid=Test&c=Test&idfv=<IDFV>` "https://app.appsflyer.com/<app_id>?pid=Test&c=Test&idfv=<IDFV>"
14. `pid` and `c` meaning. "pid parameter: Specify the name of the media source to which the install is attributed." / "c parameter: Specify the name of the campaign."
15. Third-party Android store: add `af_r`. "add the af_r parameter to the attribution link"
16. Works for unpublished apps. "You can perform these tests even if the app is still pending"
17. Pending app message is expected; install from APK/Android Studio or TestFlight/Xcode. "The app you are looking for is not available in the market yet."
18. iOS without a registered device: Protect360 may flag the click; use `pid=ios_testing`. "add the following query parameter to your link: pid=ios_testing"
19. Install latency in dashboard. "Allow up to 30 minutes for the install to appear in the app's dashboard."
20. In-app event latency in dashboard. "Allow up to 60-70 minutes for the events to appear in the dashboard."
21. Retargeting test link must carry `is_retargeting=true` and the advertising ID: `https://app.appsflyer.com/<app_id>?pid=Test&c=Test&is_retargeting=true&advertising_id=<GAID>` "Make sure to include the retargeting parameter, is_retargeting=true, and the advertising ID."
22. Re-attribution test = uninstall, click, reinstall, on a device that is NOT registered. "Make sure your test device is not registered."
23. Re-engagement test: set minimum time between conversions to None. "For testing purposes, set the minimum time between conversions to None."
24. Organic test is the suggested first test. "We recommend that you start by testing an organic install."
25. Raw-data checks: Report > Raw Data Export > Installs; Retargeting > Conversions (re-engagements & re-attributions). "From the Retargeting list, click Conversions (re-engagements & re-attributions), and then download the report."
26. Limitation with registered devices. "remove the af_inactivity_window parameter from the testing link"
27. iOS link delivery. "Don't paste the link in the iOS Notes app and click the link."

NOT STATED in this article
- NOT STATED: how long test results are kept, or any cap on tests.
- NOT STATED: the developer-side test procedure (pointer only: "See the Dev Hub's Integration testing articles").
- NOT STATED: whether the SDK Integration Tests page is a premium feature.

Changes / dated notes
- "The live event viewer replaces the legacy in-app event testing tool."
- CTV section lists Android TV, Apple TV (tvOS), Amazon Fire TV, PBA web events as special test cases.

---

## 4. Registering test devices

- Article id: 207031996 (file `hc-207031996.txt`)
- URL: https://support.appsflyer.com/hc/en-us/articles/207031996
- UPDATED: 2026-12-09T14:22:02Z (EDITED: 2026-11-06T14:34:39Z)

Facts

1. Why register: repeated installs on one device are otherwise not recorded. "the re-attribution window limits install attributions to one per 90-day window"
2. Consequence without registration. "if you repeatedly use the same device to test install attributions, nothing is recorded"
3. What registering does. "A registered test device prevents installs from being recorded as reinstalls."
4. Registration = OS + device identifier. "selecting the device's operating system (Android, iOS, or Windows), and adding the device identifier"
5. Method A: the My Device ID by AppsFlyer app, which auto-registers. "The device will be automatically listed on the Test devices page."
6. App method limit on iOS 14+: only if ATT is implemented and you test as a consenting user. "When this is not the case use the manual method."
7. App method does not work with 2FA accounts. "the app does not support 2FA authentication"
8. Method B: manual, by any account user: Settings > Test Devices > + Add device. "Any account user can directly register a test device"
9. Scope: account-wide. "Registered test devices are available to all apps that belong to the account."
10. Partners. "Ad networks need to ask an advertiser to add devices; agencies can add their own devices."
11. Android identifiers: AID (GAID or OAID), IMEI, Android ID. "Android: AID (GAID or OAID), IMEI, Android ID"
12. IMEI / Android ID only if the app collects them (`setCollectImei`, `setCollectAndroidID`). "Make sure that the developer used setCollectImei to collect the ID."
13. iOS identifiers: IDFA, IDFV. "iOS: IDFA, IDFV"
14. Manual form fields: Name (English letters only), OS, Device ID type, Device ID. "Name (only use English letters): Enter a unique identifying name for the device."
15. Activation delay. "it may take a few minutes to register in the system and function as intended"
16. Two identifiers on one device: add a second entry with the same name. "Use the same name for the test device, and add the 2nd identifier."
17. Limit. "A maximum of 200 devices can be registered per account."
18. Use IDFA when ATT is implemented and you tap Allow. "make sure to click Allow in the ATT prompt"
19. Use IDFV when ATT is declined or not implemented. "When IDFA is not accessible, IDFV is your only option."
20. IDFV needs the developer-installed IDFV test tool app, which also stops IDFV resets on reinstall. "each reinstall triggers iOS to reset the IDFV"
21. Non-registered testing falls back to probabilistic modeling. "In this instance, probabilistic modeling is used for attribution."
22. Non-registered repeated installs only work if one of: iOS SDK v6.8.0 or below, reinstall detection disabled, or `is_retargeting="true"` on the link. "Reinstall detection is disabled for the app (not recommended for live apps)."
23. iOS fraud flag avoidance. "add the query parameter pid=\"ios_testing\" to your test attribution link"

NOT STATED in this article
- NOT STATED: whether a registered device's test installs are excluded from production dashboards or billing.
- NOT STATED: an expiry for a registration.
- The delete path given is "in the upper-right click on your email address" > Test devices, which differs from the add path (Settings -> Test Devices); the article does not reconcile the two.

Changes / dated notes
- "On an iOS 14.5+ device, if you want to allow IDFA collection, tap Allow when the ATT prompt displays."
- Android ID dial code "may not work on newer devices".

---

## 5. Integrate SDK (Android) - dev hub

- Dev slug: integrate-android-sdk (file `dev-integrate-android-sdk.txt`)
- URL: https://dev.appsflyer.com/hc/docs/integrate-android-sdk
- UPDATED: no ISO date in file; page footer says "Updated 2 months ago" (as read 2026-12-10)

Facts

1. Prerequisite: applicationId must equal the AppsFlyer app ID. "applicationId's value (in the defaultConfig block) matches the app's app ID in AppsFlyer"
2. Dev key is required to initialize. "Get the AppsFlyer dev key. It is required to successfully initialize the SDK."
3. NOT STATED: what the dev key is or where in the dashboard it is found (the page only links "Get the AppsFlyer dev key").
4. Where to initialize. "It's recommended to initialize the SDK in the global Application class/subclass."
5. Why there. "That is to ensure the SDK can start in any scenario (for example, deep linking)."
6. Import, Java: `import com.appsflyer.AppsFlyerLib;` Kotlin: `import com.appsflyer.AppsFlyerLib` "In your global Application class, import AppsFlyerLib:"
7. Init, Java: `AppsFlyerLib.getInstance().init(<YOUR_DEV_KEY>, null, this);` Kotlin: `AppsFlyerLib.getInstance().init(<YOUR_DEV_KEY>, null, this)` "In the global Application onCreate, call init with the following arguments:"
8. Init arguments: dev key; nullable `AppsFlyerConversionListener`; Application Context. "The second argument is a Nullable AppsFlyerConversionListener."
9. Pass null if conversion data is not needed. "we recommend passing a null as the second argument"
10. Start, Java: `AppsFlyerLib.getInstance().start(this);` Kotlin: `AppsFlyerLib.getInstance().start(this)` "In the Application's onCreate method, after calling init, call start"
11. Deferring start (consent pattern): call start from an Activity, keep init in Application. "init should still be called in the Application class."
12. Stated consent use case. "call start after getting the user's consent"
13. Deferred start must pass the Activity Context. "Failing to pass the activity context will not trigger the SDK, thus losing attribution data and in-app events."
14. Start with listener, Java first line: `AppsFlyerLib.getInstance().start(getApplicationContext(), <YOUR_DEV_KEY>, new AppsFlyerRequestListener() {` Kotlin: `AppsFlyerLib.getInstance().start(this, <YOUR_DEV_KEY>, object : AppsFlyerRequestListener {` "create an AppsFlyerRequestListener object and pass it as the third argument of start"
15. Listener callbacks: `public void onSuccess()` and `public void onError(int i, @NonNull String s)`; Kotlin `override fun onError(errorCode: Int, errorDesc: String)`. "The onSuccess() callback method is invoked for every 200 response to an attribution request made by the SDK."
16. Full example class: `public class AFApplication extends Application {` with `super.onCreate();` then init then start. "The following example demonstrates how to initialize and start the SDK from the Application class."
17. Sessions: `af_app_opened` is sent on open/foreground. "The SDK sends an af_app_opened message whenever the app is opened or brought to the foreground."
18. Minimum interval: `setMinTimeBetweenSessions`, default 5 seconds. "The default interval is 5 seconds."
19. Manual session: `logSession`. "You can log sessions manually by calling logSession."
20. Debug logs, Java: `AppsFlyerLib.getInstance().setDebugLog(true);` Kotlin: `AppsFlyerLib.getInstance().setDebugLog(true)` "You can enable debug logs by calling setDebugLog:"
21. Call it first. "make sure to call setDebugLog before invoking other SDK methods"
22. Turn it off for release. "make sure debug logs are disabled before distributing the app"
23. Test = attribution link + registered test device + inspect conversion data. "Installing the app on a registered test device."
24. Debug app via Gradle: `applicationIdSuffix ".debug"`; gives `com.your.app.debug` as a separate app ID in AppsFlyer. "Debug apps differ from production apps in that they have a different app ID"

NOT STATED on this page
- NOT STATED: a "manual start" flag or API by that name; the page only describes deferring `start` to an Activity.
- NOT STATED: Gradle dependency line, permissions, or minimum Android version (those are on the separate Import SDK page).
- NOT STATED: which SDK major version this page documents. The navigation lists both "Android SDK 7" and "Android SDK 6" trees and the saved text does not say which tree this page belongs to.
- Text/code mismatch to flag: prose says "The onError(String error) callback method" while the code shows `onError(int i, @NonNull String s)`.

Changes / dated notes
- Navigation shows "Android SDK 7", "Migrate Android SDK to V7" and "Integrate SDK with AI" entries alongside "Android SDK 6" (as read 2026-12-10).
- Listener classes marked legacy in navigation: "AppsFlyerInAppPurchaseValidatorListener (LEGACY)", "AppsFlyerAdRevenue [LEGACY]".

---

## 6. Integrate SDK (iOS) - dev hub

- Dev slug: integrate-ios-sdk (file `dev-integrate-ios-sdk.txt`)
- URL: https://dev.appsflyer.com/hc/docs/integrate-ios-sdk
- UPDATED: no ISO date in file; page footer says "Updated 2 months ago" (as read 2026-12-10)

Facts

1. Placeholders. "<APPLE_APP_ID>: The Apple App ID (without the id prefix)."
2. Import, Objective-C: `#import <AppsFlyerLib/AppsFlyerLib.h>` Swift: `import AppsFlyerLib` "Import AppsFlyerLib:"
3. Where to configure. "In didFinishLaunchingWithOptions configure your Apple App ID and AppsFlyer dev key:"
4. Dev key and app ID, Objective-C (step 2): `[[AppsFlyerLib shared] setAppsFlyerDevKey:@"<YOUR_DEV_KEY>"];` and `[[AppsFlyerLib shared] setAppleAppID:@"<APPLE_APP_ID>"];`
5. Dev key and app ID, Swift: `AppsFlyerLib.shared().appsFlyerDevKey = "<YOUR_DEV_KEY>"` and `AppsFlyerLib.shared().appleAppID = "<APPLE_APP_ID>"`
6. Same in the Objective-C full example, property style: `[AppsFlyerLib shared].appsFlyerDevKey = @"<YOUR_DEV_KEY>";` and `[AppsFlyerLib shared].appleAppID = @"<APPLE_APP_ID>";`
7. Where to start. "In applicationDidBecomeActive, call start:"
8. Start, Objective-C: `[[AppsFlyerLib shared] start];` Swift: `AppsFlyerLib.shared().start()` inside `func applicationDidBecomeActive(_ application: UIApplication) {`
9. SceneDelegate apps: add a `UIApplicationDidBecomeActiveNotification` observer that runs start. "Do the following only if you use SceneDelegates:"
10. SceneDelegate Swift line (full example): `NotificationCenter.default.addObserver(self, selector: NSSelectorFromString("sendLaunch"), name: UIApplication.didBecomeActiveNotification, object: nil)` with `@objc func sendLaunch() {` calling `AppsFlyerLib.shared().start()`
11. Start with completion handler, Objective-C: `[[AppsFlyerLib shared] startWithCompletionHandler:^(NSDictionary<NSString *,id> *dictionary, NSError *error) {` Swift: `AppsFlyerLib.shared()?.start(completionHandler: { (dictionary, error) in` "To confirm that the SDK started successfully and notified the AppsFlyer servers"
12. Sessions: `af_app_opened`, conditional on start being in didBecomeActive. "providing that start is called in the didBecomeActive lifecycle event method"
13. Interval property `minTimeBetweenSessions`, default 5 seconds. "The default interval is 5 seconds."
14. ATT governs IDFA. "Starting iOS 14.5, IDFA access is governed by the ATT framework."
15. Only use the wait call if you will show the prompt. "Call waitForATTUserAuthorization only if you intend to call requestTrackingAuthorization somewhere in your app."
16. Exact wait call, Objective-C: `[[AppsFlyerLib shared] waitForATTUserAuthorizationWithTimeoutInterval:60];` Swift: `AppsFlyerLib.shared().waitForATTUserAuthorization(timeoutInterval: 60)`
17. Placement of the wait call. "When Initializing the SDK, before calling start In applicationDidBecomeActive, call waitForATTUserAuthorization:"
18. Timeout guidance. "If ATT prompt is displayed on app launch-a 60-second interval should be enough" (source uses a long dash here; hyphen substituted)
19. Timeout guidance, longer flow. "a 120-second interval should be enough"
20. Prompt call, Swift: `ATTrackingManager.requestTrackingAuthorization { (status) in` Objective-C: `[ATTrackingManager requestTrackingAuthorizationWithCompletionHandler:^(ATTrackingManagerAuthorizationStatus status) {` "You need to import the AppTrackingTransparency framework to call requestTrackingAuthorization."
21. Apple constraints quoted. "requestTrackingAuthorization is invoked only if the app is in the UIApplicationStateActive state."
22. Debug flag, Objective-C: `[AppsFlyerLib shared].isDebug = true;` Swift: `AppsFlyerLib.shared().isDebug = true` "You can enable debug logs by setting isDebug to true:"
23. Set it first, turn it off for release. "make sure to set isDebug before invoking other SDK methods"
24. SKAN postback copies: Info.plist key `NSAdvertisingAttributionReportEndpoint` = `https://appsflyer-skadnetwork.com/`. "Once configured, Apple will send SKAdNetwork postback copies to AppsFlyer."
25. AdAttributionKit postback copies: key `AdAttributionKit` ("AdAttributionKit - Postback Copy URL") = `https://appsflyer-skadnetwork.com/`. "configure both postback copy endpoints in the Info.plist file"
26. App Clips attribution. "Apple App Clips attribution was introduced in iOS SDK V6.0.8."
27. Debug app ID rule. "Make sure the ID is 9 digits and starts with four 1s, for example, 111167538."
28. Debug app wiring: User-Defined Setting `AF_APP_ID`, Info.plist property `AFAppID` = `$(AF_APP_ID)`, then `AppsFlyerLib.shared().appleAppID = appID`. "Xcode will use the debug app ID that you configured in step 2"

NOT STATED on this page
- NOT STATED: what happens to events while the SDK is waiting for ATT, or what is sent when the timeout expires.
- NOT STATED: where the dev key is found in the dashboard.
- NOT STATED: a default value for the ATT timeout when the call is not made.
- NOT STATED: which SDK major version this page documents (navigation lists both "iOS SDK 7" and "iOS SDK 6" trees).
- Source inconsistency to flag: the step-level SceneDelegate Swift snippet reads `name: UIApplicationdidBecomeActiveNotification` (no dot) while the full example reads `UIApplication.didBecomeActiveNotification`. Teach the full-example form.

Changes / dated notes
- "Starting iOS 14.5, IDFA access is governed by the ATT framework."
- New AdAttributionKit postback copy section next to SKAN.
- Navigation shows "iOS SDK 7" and "Migrate iOS SDK to V7" (as read 2026-12-10).

---

## 7. In-app events (Android SDK) - dev hub

- Dev slug: in-app-events-android (file `dev-in-app-events-android.txt`)
- URL: https://dev.appsflyer.com/hc/docs/in-app-events-android
- UPDATED: no ISO date in file; page footer says "Updated 2 months ago" (as read 2026-12-10)

Facts

1. Anatomy: event name + event values (key-value parameters). "Event values: an object made up of key-value pairs called event parameters"
2. Predefined names are SDK constants prefixed `af_`. "Use the constants instead of raw strings: it avoids naming mistakes"
3. Custom names must not use the prefix. "don't prefix custom event names with af_"
4. Event name limit and characters. "Valid custom event names: up to 100 characters, non-English characters supported."
5. Event parameter limit. "Valid custom event parameters: up to 1000 characters (longer values may be truncated)."
6. Money values format. "digits and decimals only (e.g. 5 or 5.2), up to 5 digits after the decimal point"
7. Imports, Java: `import com.appsflyer.AFInAppEventType; // Predefined event names` and `import com.appsflyer.AFInAppEventParameterName; // Predefined parameter names`
8. Exact signature as shown:
   ```java
   void logEvent(Context context,
    java.lang.String eventName,
    java.util.Map<java.lang.String,java.lang.Object> eventValues,
    AppsFlyerRequestListener listener)
   ```
   "logEvent takes 4 arguments:"
9. Fourth argument is optional. "The fourth argument (listener) is an optional AppsFlyerRequestListener"
10. Wishlist example, Java:
    ```java
    Map<String, Object> eventValues = new HashMap<String, Object>();
    eventValues.put(AFInAppEventParameterName.PRICE, 1234.56);
    eventValues.put(AFInAppEventParameterName.CONTENT_ID,"1234567");
    AppsFlyerLib.getInstance().logEvent(getApplicationContext(),
     AFInAppEventType.ADD_TO_WISHLIST , eventValues);
    ```
    Kotlin opens with `val eventValues = HashMap<String, Any>() `
11. Revenue example, Java:
    ```java
    Map<String, Object> eventValues = new HashMap<String, Object>();
    eventValues.put(AFInAppEventParameterName.CONTENT_ID, <ITEM_SKU>);
    eventValues.put(AFInAppEventParameterName.CONTENT_TYPE, <ITEM_TYPE>);
    eventValues.put(AFInAppEventParameterName.REVENUE, 200);
    AppsFlyerLib.getInstance().logEvent(getApplicationContext(), 
     AFInAppEventType.PURCHASE, eventValues);
    ```
    "The purchase event above has $200 in revenue, appearing as revenue in the dashboard."
12. Revenue example, Kotlin:
    ```kotlin
    val eventValues = HashMap<String, Any>() 
    eventValues.put(AFInAppEventParameterName.CONTENT_ID, <ITEM_SKU>)
    eventValues.put(AFInAppEventParameterName.CONTENT_TYPE, <ITEM_TYPE>)
    eventValues.put(AFInAppEventParameterName.REVENUE, 200)
    AppsFlyerLib.getInstance().logEvent(getApplicationContext(), 
     AFInAppEventType.PURCHASE, eventValues)
    ```
13. Revenue goes on any event, positive or negative. "You can populate it with any numeric value, positive or negative."
14. Revenue formatting. "The revenue value should not contain comma separators, currency signs, or text."
15. Currency: `eventValues.put(AFInAppEventParameterName.CURRENCY, "USD");` "The currency code should be a 3 character ISO 4217 code"
16. Default currency. "The default currency is USD"
17. Net revenue has no constant: `eventValues.put("af_net_revenue", 140); // net (custom key)` "There is no predefined SDK constant for this parameter, so pass the string key directly."
18. Negative revenue: `eventValues.put(AFInAppEventParameterName.REVENUE, -1234.56);` logged under custom name `"cancel_purchase"`. "The revenue value is preceded by a minus sign"
19. ROI360 caution (ROI360 is a subscription). "should avoid using the AFInAppEventParameterName.REVENUE(af_revenue) parameter in their in-app events. Doing so can result in duplicate revenue being reported."
20. Listener on logEvent: `new AppsFlyerRequestListener() {` with `onSuccess()` and `onError(int i, @NonNull String s)`. "You can provide logEvent with a AppsFlyerRequestListener object when recording in-app events."
21. Error codes: 10 "Event timeout. Check 'minTimeBetweenSessions' param"; 11 "Skipping event because 'isStopTracking' enabled"; 40 network error; 41 "No dev key"; 50 "Status code failure" + response code.
22. Offline cache size. "The cache holds up to 40 events. Anything beyond that, until the next successful response, is discarded."
23. Cached events are re-sent one by one. "one network request per event (unbatched)"
24. Events before start are cached. "the SDK will cache in-app events until start is invoked"
25. Constant naming conventions. "Predefined event name constants follow a AFInAppEventType.EVENT_NAME naming convention. For example, AFInAppEventType.ADD_TO_CART"
26. Event name constants listed (27): `af_level_achieved` LEVEL_ACHIEVED, `af_add_payment_info` ADD_PAYMENT_INFO, `af_add_to_cart` ADD_TO_CART, `af_add_to_wishlist` ADD_TO_WISHLIST, `af_complete_registration` COMPLETE_REGISTRATION, `af_tutorial_completion` TUTORIAL_COMPLETION, `af_initiated_checkout` INITIATED_CHECKOUT, `af_purchase` PURCHASE, `af_rate` RATE, `af_search` SEARCH, `af_spent_credits` SPENT_CREDITS, `af_achievement_unlocked` ACHIEVEMENT_UNLOCKED, `af_content_view` CONTENT_VIEW, `af_list_view` LIST_VIEW, `af_travel_booking` TRAVEL_BOOKING, `af_share` SHARE, `af_invite` INVITE, `af_login` LOGIN, `af_re_engage` RE_ENGAGE, `af_update` UPDATE, `af_location_coordinates` LOCATION_COORDINATES, `af_customer_segment` CUSTOMER_SEGMENT, `af_subscribe` SUBSCRIBE, `af_start_trial` START_TRIAL, `af_ad_click` AD_CLICK, `af_ad_view` AD_VIEW, `af_opened_from_push_notification` OPENED_FROM_PUSH_NOTIFICATION.
27. Parameter constants with types (selection): `af_revenue` REVENUE float; `af_price` PRICE float; `af_quantity` QUANTITY int; `af_currency` CURRENCY String; `af_content_id` CONTENT_ID String; `af_content_type` CONTENT_TYPE String; `af_content` CONTENT String[]; `af_content_list` CONTENT_LIST String[]; `af_order_id` ORDER_ID String; `af_receipt_id` RECEIPT_ID String; `af_validated` VALIDATED boolean; `af_customer_user_id` CUSTOMER_USER_ID String; `af_registration_method` REGISTRATION_METHOD String; `af_projected_revenue` PROJECTED_REVENUE float; `af_purchase_currency` PURCHASE_CURRENCY String; `af_param_1` to `af_param_10` String.
28. Purchase validation pointer only. "AppsFlyer provides server verification for in-app purchases. For more information see Validate and log purchase"

NOT STATED on this page
- NOT STATED: Swift or Objective-C code (this is the Android page; only Java and Kotlin are given).
- NOT STATED: what happens to a name longer than 100 characters, or how non-English names display in dashboards (only "non-English characters supported").
- NOT STATED: any purchase deduplication by `af_order_id`.
- NOT STATED: constants for `first_purchase` or `af_first_purchase` (neither exists in the list).

Changes / dated notes
- New "Logging net revenue" section with `af_net_revenue` as a custom key.
- ROI360 note steering subscribers to "the purchase connector and the ad revenue SDK API".

---

## 8. Android Unified Deep Linking (UDL) - dev hub

- Dev slug: dl_android_unified_deep_linking (file `dev-dl_android_unified_deep_linking.txt`)
- URL: https://dev.appsflyer.com/hc/docs/dl_android_unified_deep_linking
- UPDATED: no ISO date in file; page footer says "Updated 4 months ago" (as read 2026-12-10)

Facts

1. What UDL is. "Unified deep linking (UDL) enables you to send new and existing users to a specific in-app activity"
2. SDK requirement. "UDL requires AppsFlyer Android SDK V6.1+."
3. What is NOT in the UDL payload for new users. "For new users, the UDL method only returns parameters relevant to deferred deep linking: deep_link_value and deep_link_sub1-10."
4. Other parameters return null. "If you try to get any other parameters (media_source, campaign, af_sub1-5, etc.), they return null."
5. Flow: click > app opens (App Links or URI scheme) or store then open > SDK runs UDL > callback. "The UDL API calls back the onDeepLinking() method in the DeepLinkListener class."
6. Result object. "The onDeepLinking() method gets a DeepLinkResult object."
7. Status values in prose and code: "Status (Found/Not found/Error)"; code enums `DeepLinkResult.Status.FOUND`, `DeepLinkResult.Status.NOT_FOUND`, `DeepLinkResult.Status.ERROR`.
8. Payload for existing users is richer. "all parameters contained in the link parameter of the OneLink attribution link"
9. Register the listener before start. "Use the subscribeForDeepLink() method (from AppsFlyerLib), before calling start, to register the DeepLinkListener interface listener."
10. Accessors: `getStatus()`, `getError()`, `getDeepLink()`. "For when the status is found, use getDeepLink() to retrieve the DeepLink object."
11. `getDeepLinkValue()` reads `deep_link_value`. "Use getDeepLinkValue() to retrieve the deep_link_value."
12. Sub-values: `getStringValue("deep_link_sub1")`. "Do the same for deep_link_sub2-10 parameters, changing the string value as required."
13. Marketer/developer split. "The deep_link_value is set by the marketer in the URL and used by the developer to redirect the user"
14. Worked values. "to give a 10% discount, the value of deep_link_sub1 can be 10"
15. Java code as shown (copied verbatim, including its apparent typos: no `() {` after `new DeepLinkListener`, and an undeclared `dlData`):
    ```java
    appsflyer.subscribeForDeepLink(new DeepLinkListener
     @Override
     public void onDeepLinking(@NonNull DeepLinkResult deepLinkResult) {
     DeepLinkResult.Status dlStatus = deepLinkResult.getStatus();
     if (dlStatus == DeepLinkResult.Status.FOUND) {
     Log.d(LOG_TAG, "Deep link found");
     } else if (dlStatus == DeepLinkResult.Status.NOT_FOUND) {
     Log.d(LOG_TAG, "Deep link not found");
     return;
     } else {
     // dlStatus == DeepLinkResult.Status.ERROR
     DeepLinkResult.Error dlError = deepLinkResult.getError();
     Log.d(LOG_TAG, "There was an error getting Deep Link data: " + dlError.toString());
     return;
     }
     DeepLink deepLinkObj = deepLinkResult.getDeepLink();
    ```
16. Deferred check, Java: `if (deepLinkObj.isDeferred()) {` Kotlin: `if (deepLinkObj.isDeferred == true) {` "// An example for using is_deferred"
17. Value read, Java: `fruitName = deepLinkObj.getDeepLinkValue();` Kotlin: `val fruitName = deepLinkObj.deepLinkValue`
18. Kotlin code as shown:
    ```kotlin
    AppsFlyerLib.getInstance().subscribeForDeepLink(object : DeepLinkListener{
     override fun onDeepLinking(deepLinkResult: DeepLinkResult) {
     when (deepLinkResult.status) {
     DeepLinkResult.Status.FOUND -> {
    ```
    and later `var deepLinkObj: DeepLink = deepLinkResult.deepLink`
19. Background + non-standard LaunchMode gotcha. "onDeepLinking is not called when the app is running in the background and Application LaunchMode is not standard."
20. Fix as shown: `protected void onNewIntent(Intent intent)` calling `super.onNewIntent(intent);` then `setIntent(intent);`
21. Legacy links (no `deep_link_value`): new users go through `onConversionDataSuccess`. "New users using legacy links are handled by onConversionDataSuccess in the context of Extended Deferred Deep Linking."
22. Template anatomy example. "This example uses the OneLink subdomain onelink-basic-app.onelink.me and the OneLink template ID H5hv"
23. Test link example: `https://onelink-basic-app.onelink.me/H5hv?pid=my_media_source&deep_link_value=apples&deep_link_sub1=23` "The parameters should be added as query parameters."
24. Both link forms work for testing. "Both short and long OneLink URLs can be used."
25. DDL test prerequisites: UDL done, device registered, debug mode on, app not installed. "Make sure the app isn't installed on your device"
26. Expected debug log for a deferred match shows payload fields `deep_link_value`, `deep_link_sub1`, `is_deferred`, `match_type`, `timestamp`, `click_http_referrer`, `media_source`, `campaign`, `campaign_id`, `af_sub1`-`af_sub5` (the attribution ones empty). "\"match_type\":\"probabilistic\""
27. Direct deep link payload fields in the log: `path`, `scheme`, `link`, `host`, `deep_link_sub1`, `deep_link_value`, `is_deferred` false. "\"is_deferred\":false}\",\"status\":\"FOUND\"}"
28. App Links troubleshooting: `adb shell pm get-app-links <PACKAGE_NAME>` "If the subdomain isn't verified, it shows 1024."

NOT STATED on this page
- NOT STATED: Swift or Objective-C UDL code (this is the Android page; iOS has its own page not in this set).
- NOT STATED: the click lookback window for UDL deferred matching (the "up to 15 minutes" figure is in the OneLink help article, section 1).
- NOT STATED: a full list of `DeepLink` getters beyond `getDeepLinkValue()`, `getStringValue()`, `isDeferred()`.
- NOT STATED: conversion/attribution data access for new users under UDL beyond "they return null" (pointer to Extended Deferred Deep Linking only).

Changes / dated notes
- Sample logs are from SDK v6.9.0 ("Initializing AppsFlyer SDK: (v6.9.0.126)") with a 2022-12-06 timestamp, so the log format is illustrative, not current-version proof.
- Privacy callout "UDL privacy protection" leads the page.
