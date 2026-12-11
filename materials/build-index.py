"""Writes index.html. Session cards, paths and the knowledge map data come from one list;
the map data is serialised with json.dumps (never an f-string). Run: python3 materials/build-index.py"""
import json, os, sys, html
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STYLE = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), sys.argv[1] if len(sys.argv) > 1 else "index-style.txt")).read()

LEADER = [
  ("a1-what-a-measurement-partner-does.html", "🧭", "What a measurement partner does", "#34D399",
   "One app and three honest counts: the store's download, the ad network's engagement and AppsFlyer's first launch. Where AppsFlyer sits, and what organic really means.",
   "start", ["Three counts", "Organic"]),
  ("a2-who-gets-the-install.html", "🎯", "Who gets the install", "#34D399",
   "Attribution methods and their priority, click over view, lookback windows and their defaults, self-reporting networks, re-attribution and retargeting, with a live window lever.",
   None, ["Lookback windows", "Last touch"]),
  ("a3-the-event-and-revenue-contract.html", "🧾", "The event and revenue contract", "#FBBF24",
   "An event plan as a contract between marketing, the developer and the data team: names, parameters, revenue and currency, and what a missing currency turns into.",
   None, ["Event plan", "af_revenue"]),
  ("a4-what-privacy-took-away.html", "🕶️", "What privacy took away", "#FBBF24",
   "App Tracking Transparency, SKAdNetwork postbacks and conversion values, aggregated privacy, and what an iOS number can and cannot tell you now.",
   None, ["ATT", "SKAN"]),
  ("a5-can-i-trust-this-number.html", "⚖️", "Can I trust this number", "#FB923C",
   "Why the store, the ad network and AppsFlyer disagree, the documented causes one by one, the shapes that suggest fraud, with a live discrepancy splitter.",
   None, ["Discrepancies", "Fraud shapes"]),
  ("a6-reading-roas-cohorts-and-ltv.html", "📈", "Reading ROAS, cohorts and LTV", "#F87171",
   "Lifetime value data against activity data, eCPI, ARPU, ROI and ROAS as documented, cohorts and retention, and the one-page readout a leader should ask for.",
   "capstone", ["LTV vs activity", "ROAS"]),
]
BUILDER = [
  ("b1-sdk-integration-and-test-devices.html", "🧱", "SDK integration and test devices", "#34D399",
   "The dev key and app ID, init and start on Android and iOS as documented, debug logs, the ATT wait, test devices, and why a repeat install never shows up.",
   "start", ["init and start", "Test devices"]),
  ("b2-attribution-links-onelink-and-deep-linking.html", "🔗", "Attribution links, OneLink and deep linking", "#34D399",
   "The parameters that name a media source and a campaign, OneLink for email and the QR code on the tin, deep linking, and eight links parsed and audited.",
   None, ["pid and c", "OneLink"]),
  ("b3-in-app-events-revenue-and-server-to-server.html", "🛒", "In-app events, revenue and server-to-server", "#FBBF24",
   "Event names and parameters, af_revenue and af_currency, the customer user ID, server-to-server events and what is never deduplicated, with an event-plan audit.",
   None, ["Event structure", "S2S events"]),
  ("b4-skan-and-consent-in-the-data.html", "🔐", "SKAN and consent in the data", "#FBBF24",
   "What consent leaves in a raw row, SKAN postbacks, and a 6-bit conversion value schema encoded and decoded by hand.",
   None, ["Conversion value", "Consent"]),
  ("b5-getting-the-data-out.html", "📤", "Getting the data out", "#FB923C",
   "The export page, Pull API, Push API, Data Locker and Master API, the field dictionary, two spellings of every column, and a first profile of the files.",
   None, ["Raw data reports", "Field dictionary"]),
  ("b6-reconciling-installs-and-events.html", "🧮", "Reconciling installs and events", "#FB923C",
   "Duplicates, missing currency, time zones and install-day drift, reinstall rows, the store gap split into its causes, and event-plan conformance.",
   None, ["Deduplication", "Time zones"]),
  ("b7-fraud-signals-in-raw-data.html", "🚩", "Fraud signals in raw data", "#FB923C",
   "Click-to-install time by media source, the click-flooding shape and the hijack spike, published benchmarks, and a flag rule you can read line by line.",
   None, ["CTIT", "Click flooding"]),
  ("b8-the-validation-and-metrics-bench.html", "🎛️", "The validation and metrics bench", "#F87171",
   "Twelve checks on 1,750 install rows and 6,789 event rows, then a five-rung ladder to installs, eCPI, ROAS, ROI, ARPU and retention, with two levers and three break buttons.",
   "capstone", ["Validation ladder", "Metric building"]),
]

def cards(rows, track):
    out = []
    for i, (f, icon, title, diff, blurb, flag, _) in enumerate(rows, 1):
        label = f"{track} session {i}" + (" · start here" if flag == "start" else "")
        meta = ""
        if flag == "start":
            meta = '\n        <span class="meta"><span class="pill amber">▶ Start here</span></span>'
        elif flag == "capstone":
            meta = f'\n        <span class="meta"><span class="pill amber">the {track.lower()} capstone</span></span>'
        out.append(f'''      <a class="course-card" href="courses/{f}" style="--diff:{diff}">
        <span class="cicon">{icon}</span>
        <span class="cnum">{label}</span>
        <h3>{html.escape(title)}</h3>
        <p>{html.escape(blurb)}</p>{meta}
      </a>''')
    return "\n".join(out)

SHORT = {"What a measurement partner does": "Measurement partner", "Who gets the install": "Who gets the install",
         "The event and revenue contract": "Event contract", "What privacy took away": "Privacy",
         "Can I trust this number": "Trust the number", "Reading ROAS, cohorts and LTV": "ROAS and LTV",
         "SDK integration and test devices": "SDK + test devices", "Attribution links, OneLink and deep linking": "Links + OneLink",
         "In-app events, revenue and server-to-server": "Events + revenue", "SKAN and consent in the data": "SKAN + consent",
         "Getting the data out": "Data out", "Reconciling installs and events": "Reconciling",
         "Fraud signals in raw data": "Fraud signals", "The validation and metrics bench": "The bench"}
mm = {"title": "AppsFlyer for\nMarketing Attribution", "centerColor": "#1757C2", "sessions": []}
for rows in (LEADER, BUILDER):
    for f, icon, title, diff, blurb, flag, concepts in rows:
        mm["sessions"].append({"label": SHORT.get(title, title), "href": "courses/" + f, "color": diff,
                               "concepts": [{"label": c, "href": "courses/" + f} for c in concepts]})

L = lambda i: "courses/" + LEADER[i - 1][0]
B = lambda i: "courses/" + BUILDER[i - 1][0]
def path(name, steps, note):
    parts = []
    for i, (href, lab) in enumerate(steps):
        if i: parts.append('        <span class="parr">→</span>')
        parts.append(f'        <a class="pstep" href="{href}">{lab}</a>')
    return f'      <div class="path"><b>{name}</b>\n' + "\n".join(parts) + f'\n        <span style="font-size:.82rem;color:var(--muted)">{note}</span>\n      </div>'

PAGE = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="Fourteen sessions on AppsFlyer for marketing attribution: what a measurement partner counts, who gets the install, events and revenue, privacy, discrepancies and fraud shapes, ROAS and LTV, and builder sessions from the SDK to a validation and metrics bench.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="AppsFlyer for Marketing Attribution - Learn with Phoebe">
<meta property="og:description" content="On 1,750 constructed install rows, ROAS reads 1097.3% as delivered and 118.5% once duplicates, currencies, time zones and two flagged sources are handled. The bench shows which fix moved it.">
<meta property="og:url" content="https://phoebefu6.github.io/learn-appsflyer-with-phoebe/">
<meta property="og:image" content="https://phoebefu6.github.io/learn-appsflyer-with-phoebe/assets/og-cover.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="AppsFlyer for Marketing Attribution - Learn with Phoebe">
<meta name="twitter:description" content="Implementation, data collection, data validation, metric building and analytics on AppsFlyer data, with a bench that computes every number.">
<meta name="twitter:image" content="https://phoebefu6.github.io/learn-appsflyer-with-phoebe/assets/og-cover.png">
<!-- social:end -->
<title>Learn AppsFlyer with Phoebe</title>
<link rel="stylesheet" href="assets/style.css?v=1">
{STYLE}
</head>
<body>

<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn with Phoebe · Data &amp; Analytics</div>
    <h1>AppsFlyer for <span class="accent">Marketing Attribution</span></h1>
    <p class="sub">AppsFlyer counts the first time an app is opened and decides which media source, if any, gets the credit. Everything a marketing team later calls installs, ROAS or LTV is built on that count and on the events the app sends afterwards. Six leader sessions teach you to read those numbers and to know when not to trust them, with no code and no account. Eight builder sessions follow the data from the SDK to the warehouse on the constructed Kettle &amp; Co, and end in a bench that validates the raw rows before it builds a single metric.</p>
    <div class="stats-row">
      <div class="stat"><b data-count="14">14</b><span>sessions, two tracks</span></div>
      <div class="stat"><b data-count="1750">1750</b><span>install rows on the bench</span></div>
      <div class="stat"><b data-count="12">12</b><span>validation checks</span></div>
      <div class="stat"><b data-count="7">7</b><span>build-alongs really run</span></div>
      <div class="stat"><b data-count="45">45</b><span>min per session</span></div>
    </div>
  </div>
</header>

<main class="wrap">

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Leader track 🧭 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· six sessions, no code, no account</span></h2>
      <p class="plede">For marketing, product and data leaders who sign off on app budgets. What gets counted and when, who gets the credit, what the app must send, what privacy removed, when a number is safe to act on, and how to read ROAS, cohorts and LTV.</p>
    </div>

    <div class="course-grid">
{cards(LEADER, "Leader")}
    </div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Builder track 🔬 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· eight sessions, a laptop, no AppsFlyer account</span></h2>
      <p class="plede">The Builder spine is implementation, data collection, data validation, metric building and analytics, in that order. SDK and dashboard steps are shown from AppsFlyer's official documentation and labelled. Every query runs on a laptop against constructed rows, with the tool and version named.</p>
    </div>

    <div class="course-grid">
{cards(BUILDER, "Builder")}
    </div>
    <p class="bench-link"><a href="courses/b8-the-validation-and-metrics-bench.html#bench">🎛️ Open the validation and metrics bench →</a></p>

    <div class="diff-legend">
      <span><i style="background:#34D399"></i>start here</span>
      <span><i style="background:#FBBF24"></i>foundations</span>
      <span><i style="background:#FB923C"></i>hands-on</span>
      <span><i style="background:#F87171"></i>advanced and capstone</span>
    </div>
  </section>

  <section class="section">
    <div class="paths">
      <h2>Choose your path 🗺️</h2>
      <p class="plede">Three doors into the same data. Each track starts at its own session 1, because the definition of an install is what makes the rest arguable.</p>
{path("💼 I sign off on the app budget", [(L(1), "L1"), (L(2), "L2"), (L(5), "L5"), (L(6), "L6")], "the counts, the credit, trust, then ROAS and LTV")}
{path("🧾 I own the tracking plan", [(L(3), "L3"), (B(1), "B1"), (B(2), "B2"), (B(3), "B3"), (B(4), "B4")], "the contract, the SDK, links, events, then privacy")}
{path("🔬 I build the metrics", [(B(5), "B5"), (B(6), "B6"), (B(7), "B7"), (B(8), "B8")], "export, reconcile, fraud signals, then the bench")}
    </div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Your passport 🎫</h2>
      <p class="plede">Clear all three quiz questions in a session and it gets stamped. Fourteen stamps across both tracks, and they live in this browser only.</p>
    </div>
    <div class="pp-strip"></div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>What is real here 🧾</h2>
      <p class="plede">Pages about attribution should be exact about which of their own numbers are documented, which are computed, and which are constructed.</p>
    </div>
    <table class="clean">
      <tr><th>Claim</th><th>Status</th></tr>
      <tr><td>Definitions, windows, field names and formulas</td><td>Quoted from AppsFlyer's help center and developer hub as read on 10 December 2026, with the article named on each page. Products change: re-verify before relying on a default</td></tr>
      <tr><td>Dashboard and SDK steps</td><td>Shown, from the official documentation. Nobody needed an AppsFlyer account to write or to follow these pages, and no screen was clicked through. Premium features are tagged as such</td></tr>
      <tr><td>The bench</td><td>Computed in the page from seeded rows with defects planted in known quantities. A Python twin recomputes every figure and the two agree. It is not AppsFlyer and it is not Protect360: a real account also applies attribution, fraud and privacy rules that are not public</td></tr>
      <tr><td>Builder outputs</td><td>Really run on a laptop: DuckDB 1.5.3 with Python 3.11, and Node 22 for the link audit. Outputs are pasted as printed</td></tr>
      <tr><td>The fraud rule</td><td>Ours: two benchmarks AppsFlyer publishes and one threshold of our own, written out beside the table that uses it</td></tr>
      <tr><td>Kettle &amp; Co</td><td>Constructed: a fictional tea brand, its app, campaigns, media sources, people and every row</td></tr>
      <tr><td>The AppsFlyer Learning Portal</td><td>The official self-study route for customers. It needs a customer login and its content was not read</td></tr>
    </table>
  </section>

  <section class="section mm-section">
    <h2>The knowledge map 🧠</h2>
    <p class="mm-lede">Both tracks at a glance - hover a session to spotlight its concepts, click any node to jump in.</p>
    <div class="mm-wrap"><div id="mindmap"></div></div>
  </section>

  <footer class="pagefoot">
    <span>learn-appsflyer-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>Neighbours on the shelf: <a href="https://phoebefu6.github.io/learn-marketing-attribution-with-phoebe/">Marketing Attribution ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-marketing-analytics-with-phoebe/">Marketing Analytics ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-product-analytics-with-phoebe/">Product Analytics ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-data-observability-with-phoebe/">Data Observability ↗</a></span>
  </footer>

</main>

<script>
window.MINDMAP_DATA = {json.dumps(mm, indent=2, ensure_ascii=False)};
</script>
<script src="assets/app.js?v=1"></script>
<script src="assets/mindmap.js?v=1"></script>
</body>
</html>
'''
open(os.path.join(REPO, "index.html"), "w").write(PAGE)
print("index.html written", len(PAGE))
