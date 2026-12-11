"""Build the CONSTRUCTED Kettle & Co raw-data rows for the validation and metrics bench.

Everything here is invented (seeded, reproducible). Column names follow AppsFlyer's raw data field dictionary
(article 208387843, read 2026-12-10). Defects are planted on purpose and COUNTED in meta.planted so every
check in the bench can print rows found against rows planted.

Outputs
  materials/kettle-rows.json            compact arrays, the one input of bench_ref.py and the node runner
  assets/appsflyer-bench-data.js        the same object for the browser (json.dumps, never string building)
  materials/data/*.csv                  the same rows with documented column names, for the builder sessions

Run: python3 materials/build_kettle_rows.py
"""
import csv, json, math, os, random
from datetime import datetime, timedelta, timezone

H = os.path.dirname(os.path.abspath(__file__))
SEED = 20261210
R = random.Random(SEED)
T0 = datetime(2026, 8, 1, tzinfo=timezone.utc)
DAYS = 61                      # 2026-08-01 .. 2026-09-30 (UTC days 0..60)
END = DAYS * 86400
TZ = 3600                      # Europe/London in the window is UTC+1 (British Summer Time)
REATTR_DAYS = 90
FX_JPY_PER_GBP = 190           # constructed fixed rate
FX_GBP_PER_USD_X10 = 8         # constructed fixed rate 0.80

SOURCES = ["Facebook Ads", "Apple Search Ads", "steepmedia_int", "brewreach_int", "Email", "teabox_qr"]
CAMPAIGNS = [  # name, source idx, paid, geo (0 UK, 1 JP, 2 both)
    ("uk_subscribe_prospecting", 0, 1, 0),
    ("jp_launch_matcha", 0, 1, 1),
    ("uk_creators_boost", 0, 1, 0),      # cost never ingested: the missing-cost campaign
    ("uk_brand_search", 1, 1, 0),
    ("uk_autumn_blend_cpi", 2, 1, 0),    # click-flooding shape
    ("jp_launch_cpi", 3, 1, 1),          # hijack-style spike
    ("reorder_reminder", 4, 0, 0),
    ("tin_insert_qr", 5, 0, 2),
]
MISSING_COST = 2
EVENTS = ["af_complete_registration", "af_start_trial", "af_add_to_cart", "af_initiated_checkout",
          "af_purchase", "af_subscribe", "reorder_tapped", "brew_timer_started", "add_to_cart"]
PLAN = EVENTS[:8]              # the event plan; "add_to_cart" (no af_ prefix) is the non-plan name
EV = {n: i for i, n in enumerate(EVENTS)}

# hour-of-day weights in LOCAL time
HOURS = [1, .5, .3, .2, .2, .4, 1, 2.5, 4, 4, 3.5, 3.5, 4.5, 4.5, 3.5, 3.5, 4, 5, 6, 7, 7.5, 6.5, 4.5, 2.5]


def local_second(off_h):
    h = R.choices(range(24), HOURS)[0]
    return ((h - off_h) % 24) * 3600 + R.randrange(3600)


def norm_ctit():
    v = math.exp(math.log(600) + 2.6 * R.gauss(0, 1))
    return int(min(max(v, 25), 6.5 * 86400))


users = []   # dict per TRUE unique install


def add_user(geo, plat, quality, touches, day_lo=0, day_hi=60):
    """touches: list of (kind 0 click / 1 impression, campaign, seconds before install)"""
    day = R.randint(day_lo, day_hi)
    sec = local_second(9 if geo == 1 else 1)
    t = day * 86400 + sec
    users.append(dict(geo=geo, plat=plat, q=quality, touches=touches, t=t))


def plat_mix(p_ios):
    return 1 if R.random() < p_ios else 0


JP0 = 14     # the Japan launch day (2026-08-15)
# --- true organics ---
for _ in range(110):
    add_user(0, plat_mix(.5), .42, [])
for _ in range(90):
    add_user(1, plat_mix(.6), .42, [], JP0)
# organics carrying an old click (8-25 days) or a stale impression: a wider window pulls them into paid
for _ in range(45):
    add_user(0, plat_mix(.5), .42, [(0, R.choice([0, 4]), R.randint(8 * 86400, 25 * 86400))])
for _ in range(25):
    add_user(0, plat_mix(.5), .42, [(1, 0, R.randint(30 * 3600, 90 * 3600))])
# organics FLOODED by steepmedia_int: one click, flat between 1 hour and 7 days before the install
N_FLOOD = 240
for _ in range(N_FLOOD):
    add_user(0, plat_mix(.45), .42, [(0, 4, R.randint(3600, 7 * 86400 - 1))])
# organics HIJACKED by brewreach_int: an injected click 3-10 seconds before the first launch
N_HIJ_ORG, N_HIJ_FB = 70, 60
for _ in range(N_HIJ_ORG):
    add_user(1, 0, .42, [(0, 5, R.randint(3, 10))], JP0)
# --- Facebook Ads ---
for _ in range(240):
    add_user(0, plat_mix(.55), .34, [(0, 0, norm_ctit())])
for _ in range(60):   # view-through only
    add_user(0, plat_mix(.55), .30, [(1, 0, R.randint(600, 23 * 3600))])
for _ in range(140):
    add_user(1, plat_mix(.6), .33, [(0, 1, norm_ctit())], JP0)
for _ in range(N_HIJ_FB):   # real Facebook Ads click, then the injected brewreach click steals the last touch
    add_user(1, 0, .33, [(0, 1, R.randint(900, 3 * 86400)), (0, 5, R.randint(3, 10))], JP0)
for _ in range(110):
    add_user(0, plat_mix(.55), .36, [(0, 2, norm_ctit())])
# --- Apple Search Ads (iOS only); 50 of them also clicked a Facebook ad days earlier ---
for i in range(150):
    tch = [(0, 3, norm_ctit())]
    if i < 50:
        tch.append((0, 0, tch[0][2] + R.randint(86400, 5 * 86400)))
    add_user(0, 1, .45, tch)
# --- the two ad networks' genuine installs ---
for _ in range(40):
    add_user(0, plat_mix(.4), .30, [(0, 4, norm_ctit())])
for _ in range(50):
    add_user(1, 0, .12, [(0, 5, norm_ctit())], JP0)
# --- owned media through OneLink ---
for i in range(110):
    tch = [(0, 6, R.randint(120, 6 * 86400) if i < 70 else norm_ctit())]
    if i < 70:
        tch.append((0, 0, tch[0][2] + R.randint(3 * 86400, 14 * 86400)))
    add_user(0, plat_mix(.6), .55, tch)
for i in range(90):
    g = 0 if i < 60 else 1
    add_user(g, plat_mix(.5), .50, [(0, 7, min(norm_ctit(), 4 * 3600))], JP0 if g else 0)

R.shuffle(users)
users.sort(key=lambda u: u["t"])
NU = len(users)


def attribute(touches, lookback_days=7, vt=True, excluded=()):
    """The lever rule (a labelled simplification of the documented waterfall): the last click inside the click
    lookback window wins; with no click, the last impression inside 24 hours wins if view-through is on;
    otherwise the install is organic. Returns (campaign or -1, kind or -1, seconds or 0)."""
    best = None
    for k, c, dt in touches:
        if k == 0 and dt <= lookback_days * 86400 and CAMPAIGNS[c][1] not in excluded:
            if best is None or dt < best[2]:
                best = (c, 0, dt)
    if best is None and vt:
        for k, c, dt in touches:
            if k == 1 and dt <= 86400 and CAMPAIGNS[c][1] not in excluded:
                if best is None or dt < best[2]:
                    best = (c, 1, dt)
    return best if best else (-1, -1, 0)


# --- per-user facts: download, out-of-store, activity, events ---
for i, u in enumerate(u_ for u_ in users):
    u["id"] = 1000 + i
    r = R.random()
    u["dl"] = R.randint(20, 1800) if r < .86 else (R.randint(1800, 6 * 3600) if r < .95 else R.randint(6 * 3600, 5 * 86400))
    u["oos"] = 0
    day = u["t"] // 86400
    frail = min(1.6, max(.3, R.lognormvariate(0, .45)))
    act = {day}
    for d in range(day + 1, DAYS):
        n = d - day
        if R.random() < min(.95, u["q"] * frail * n ** -0.42):
            act.add(d)
    u["act"] = act
    u["a"] = attribute(u["touches"])

# out-of-store Android installs (a direct APK from Kettle's own site, constructed): the store never sees them
andr = [u for u in users if u["plat"] == 0 and u["a"][0] == -1]
for u in R.sample(andr, 41):
    u["oos"] = 1

events = []   # [uidx, t, name, r (amount x100 in its own currency), cur 0 GBP 1 JPY 2 USD-defaulted, order, src 0 SDK 1 S2S]
order = [50000]


def next_order():
    order[0] += R.randint(1, 4)
    return order[0]


def basket(geo):
    if geo == 1:
        return R.choice([1800, 1800, 2600, 3600, 3600, 5400, 7200]) * 100
    return R.choice([850, 1200, 1400, 1800, 1800, 2400, 3200, 4000])


for ui, u in enumerate(users):
    geo, t0 = u["geo"], u["t"]
    cur = 1 if geo == 1 else 0
    reg = R.random() < .62
    u["reg"] = reg
    if reg:
        events.append([ui, t0 + R.randint(45, 2400), EV["af_complete_registration"], 0, 0, 0, 0])
        if R.random() < .2:
            events.append([ui, t0 + R.randint(2400, 5400), EV["af_start_trial"], 0, 0, 0, 0])
    sub_day = None
    if reg and R.random() < .13 * (u["q"] / .4):
        cand = sorted(d for d in u["act"] if d - t0 // 86400 <= 10)
        sub_day = R.choice(cand)
    for d in sorted(u["act"]):
        lo = max(t0 + 60, d * 86400)
        hi = (d + 1) * 86400 - 1
        if lo >= hi or lo >= END:
            continue
        if R.random() < .16:
            events.append([ui, R.randint(lo, hi), EV["brew_timer_started"], 0, 0, 0, 0])
        if reg and R.random() < .10:
            events.append([ui, R.randint(lo, hi), EV["reorder_tapped"], 0, 0, 0, 0])
        if reg and R.random() < .30 * (u["q"] / .4):
            ta = R.randint(lo, hi - 900) if hi - 900 > lo else lo
            events.append([ui, ta, EV["af_add_to_cart"], 0, 0, 0, 0])
            if R.random() < .62:
                events.append([ui, ta + R.randint(30, 300), EV["af_initiated_checkout"], 0, 0, 0, 0])
                if R.random() < .72:
                    events.append([ui, ta + R.randint(300, 880), EV["af_purchase"], basket(geo), cur, next_order(), 0])
        if d == sub_day:
            ts = R.randint(lo, hi)
            amt = 260000 if geo == 1 else 1400
            events.append([ui, ts, EV["af_subscribe"], amt, cur, next_order(), 0])
            if ts + 30 * 86400 < END:   # the renewal arrives from Kettle's backend, server-to-server
                events.append([ui, ts + 30 * 86400 + R.randint(0, 600), EV["af_subscribe"], amt, cur, next_order(), 1])

events = [e for e in events if e[1] < END]
events.sort(key=lambda e: (e[1], e[0]))

# ---------------- planted defects (each one counted) ----------------
planted = {}
purch = [i for i, e in enumerate(events) if e[2] == EV["af_purchase"]]
R.shuffle(purch)
taken = set()


def take(n, pred):
    out = []
    for i in purch:
        if i not in taken and pred(events[i]):
            out.append(i); taken.add(i)
            if len(out) == n:
                break
    assert len(out) == n, (n, len(out))
    return out


# 1 purchases sent without af_currency: AppsFlyer's documented default is USD
mc_jp = take(14, lambda e: users[e[0]]["geo"] == 1 and users[e[0]]["plat"] == 0)
mc_uk = take(37, lambda e: users[e[0]]["geo"] == 0 and users[e[0]]["plat"] == 0)
for i in mc_jp + mc_uk:
    events[i][4] = 2
planted["missing_currency"] = len(mc_jp) + len(mc_uk)
planted["missing_currency_jp"] = len(mc_jp)
planted["missing_currency_uk"] = len(mc_uk)
# 2 purchases that carried af_price but no af_revenue: not counted as revenue
po = take(23, lambda e: users[e[0]]["plat"] == 0)
for i in po:
    events[i][3] = 0
planted["price_only_purchases"] = len(po)
# 3 the same order sent twice: once by the SDK, once server-to-server (S2S events are never deduplicated)
dups = take(64, lambda e: e[3] > 0 and e[4] != 2)
for i in dups:
    e = events[i]
    events.append([e[0], min(e[1] + R.randint(2, 90), END - 1), e[2], e[3], e[4], e[5], 1])
planted["duplicate_orders"] = len(dups)
# 4 a non-plan event name: add_to_cart without the af_ prefix (one old Android build)
carts = [i for i, e in enumerate(events) if e[2] == EV["af_add_to_cart"] and users[e[0]]["plat"] == 0]
for i in R.sample(carts, 41):
    events[i][2] = EV["add_to_cart"]
planted["non_plan_event_rows"] = 41
events.sort(key=lambda e: (e[1], e[0], e[6]))
planted["non_app_currency_rows"] = sum(1 for e in events if e[4] == 1 and e[3] > 0)

# 5 reinstalls inside the re-attribution window (the Reinstalls report loaded into the installs table)
rein = []
cands = [i for i, u in enumerate(users) if u["reg"] and u["t"] // 86400 <= 34]
for n, ui in enumerate(R.sample(cands, 62)):
    u = users[ui]
    t = u["t"] + R.randint(5 * 86400, 25 * 86400)
    t = (t // 86400) * 86400 + local_second(9 if u["geo"] == 1 else 1)
    src = (0, 0, norm_ctit()) if n < 24 else (-1, -1, 0)
    rein.append(dict(id=5000 + n, orig=ui, t=t, a=src, geo=u["geo"], plat=u["plat"], dl=R.randint(30, 900)))
planted["reinstalls"] = len(rein)

# 6 duplicate install rows: two exports overlapped on 2026-09-01 and 2026-09-02 (local days)
lo, hi = 31 * 86400 - TZ, 33 * 86400 - TZ
dup_inst = [i for i, u in enumerate(users) if lo <= u["t"] < hi]
planted["duplicate_installs"] = len(dup_inst)

# 7 time zone: installs came from the Export page (app time zone, UTC+1), events from Pull API (UTC)
planted["tz_offset_seconds"] = TZ
planted["events_before_install"] = sum(1 for e in events if e[1] < users[e[0]]["t"] + TZ)
planted["install_day_drift"] = sum(1 for u in users if (u["t"] + TZ) // 86400 != u["t"] // 86400) + \
    sum(1 for r in rein if (r["t"] + TZ) // 86400 != r["t"] // 86400)
planted["flooded_installs"] = N_FLOOD
planted["hijacked_installs"] = N_HIJ_ORG + N_HIJ_FB
planted["missing_cost_campaign"] = CAMPAIGNS[MISSING_COST][0]
planted["out_of_store_installs"] = 41

# ---------------- store console table (downloads by London-local day) ----------------
store = [[0] * DAYS for _ in range(2)]
before = 0
for u in users:
    if u["oos"]:
        continue
    d = (u["t"] - u["dl"] + TZ) // 86400
    if d < 0:
        before += 1
    else:
        store[u["plat"]][d] += 1
for r in rein:
    store[r["plat"]][(r["t"] - r["dl"] + TZ) // 86400] += 1
never = 0
for p in (0, 1):
    for d in range(DAYS):
        k = sum(1 for _ in range(store[p][d]) if R.random() < .105) + (1 if R.random() < .2 else 0)
        store[p][d] += k
        never += k
planted["never_launched_downloads"] = never
planted["downloaded_before_window"] = before

# ---------------- cost and clicks per campaign per day (pence) ----------------
delivered = {}
for u in users:
    delivered[u["a"][0]] = delivered.get(u["a"][0], 0) + 1
CPI = {0: 620, 1: 540, 2: 840, 3: 520, 4: 220, 5: 190}     # pence per delivered install (targets)
CVR = {0: .041, 1: .036, 2: .028, 3: .12, 4: .0009, 5: .38}
cost, clicks = [], []
for c, (name, s, paid, geo) in enumerate(CAMPAIGNS):
    if not paid:
        cost.append(None); clicks.append(None); continue
    start = JP0 if geo == 1 else 0
    days = DAYS - start
    w = [R.uniform(.7, 1.3) for _ in range(days)]
    tot_cost = CPI[c] * delivered.get(c, 0)
    tot_clicks = delivered.get(c, 0) / CVR[c]
    row_c = [0] * start + [int(round(tot_cost * x / sum(w))) for x in w]
    row_k = [0] * start + [int(round(tot_clicks * x / sum(w))) for x in w]
    cost.append(None if c == MISSING_COST else row_c)
    clicks.append(row_k)

# ---------------- compact object ----------------
def bits(act):
    lo = sum(1 << d for d in act if d < 30)
    hi = sum(1 << (d - 30) for d in act if d >= 30)
    return lo, hi


I = dict(id=[], t=[], pg=[], a0=[], a1=[], dl=[])
row_of = {}
for i, u in enumerate(users):
    row_of[i] = len(I["id"])
    lo_, hi_ = bits(u["act"])
    I["id"].append(u["id"]); I["t"].append(u["t"] + TZ); I["pg"].append(u["plat"] * 2 + u["geo"])
    I["a0"].append(lo_); I["a1"].append(hi_); I["dl"].append(u["dl"])
for i in dup_inst:      # exact copies
    for k in I:
        I[k].append(I[k][row_of[i]])
reinst = {}
for r in rein:
    row = len(I["id"])
    lo_, hi_ = bits({r["t"] // 86400})
    I["id"].append(r["id"]); I["t"].append(r["t"] + TZ); I["pg"].append(r["plat"] * 2 + r["geo"])
    I["a0"].append(lo_); I["a1"].append(hi_); I["dl"].append(r["dl"])
    reinst[str(row)] = [row_of[r["orig"]], r["a"][0], r["a"][1], r["a"][2]]

T = dict(u=[], kc=[], dt=[])
for i, u in enumerate(users):
    for k, c, dt in u["touches"]:
        T["u"].append(row_of[i]); T["kc"].append(k * 10 + c); T["dt"].append(dt)
E = dict(u=[], t=[], n=[], r=[], c=[], o=[], s=[])
for e in events:
    E["u"].append(row_of[e[0]]); E["t"].append(e[1]); E["n"].append(e[2]); E["r"].append(e[3])
    E["c"].append(e[4]); E["o"].append(e[5]); E["s"].append(e[6])

D = dict(
    meta=dict(
        constructed=True, seed=SEED, generated="2026-12-10",
        app=dict(name="Kettle & Co: Tea Club", android_app_id="co.kettleandco.teaclub", ios_app_id="id1620000042",
                 bundle_id="co.kettleandco.teaclub", app_currency="GBP", app_time_zone="Europe/London"),
        t0="2026-08-01T00:00:00Z", days=DAYS, tz_offset_s=TZ, reattribution_days=REATTR_DAYS,
        fx=dict(jpy_per_gbp=FX_JPY_PER_GBP, gbp_per_usd_x10=FX_GBP_PER_USD_X10,
                note="constructed fixed rates; AppsFlyer converts with hourly market rates"),
        users=NU, planted=planted),
    sources=SOURCES,
    campaigns=[dict(name=n, source=s, paid=p, geo=g) for n, s, p, g in CAMPAIGNS],
    events=EVENTS, plan=len(PLAN),
    installs=I, reinst=reinst, oos=[row_of[i] for i, u in enumerate(users) if u["oos"]],
    touches=T, ev=E, store=store, cost=cost, clicks=clicks,
)
blob = json.dumps(D, separators=(",", ":"))
open(os.path.join(H, "kettle-rows.json"), "w").write(blob)
open(os.path.join(H, "..", "assets", "appsflyer-bench-data.js"), "w").write(
    "/* CONSTRUCTED Kettle & Co rows (seed %d). Generated by materials/build_kettle_rows.py. Do not edit by hand. */\n"
    "(function (root) { var D = %s; if (typeof module !== \"undefined\" && module.exports) { module.exports = D; } "
    "else { root.APPSFLYER_BENCH_DATA = D; } })(typeof window !== \"undefined\" ? window : this);\n" % (SEED, blob))

# ---------------- CSV with the documented column names ----------------
os.makedirs(os.path.join(H, "data"), exist_ok=True)


def ts(sec):
    return (T0 + timedelta(seconds=sec)).strftime("%Y-%m-%d %H:%M:%S")


def afid(n):
    return "%d-%07d" % (1785000000000 + n * 7919, (n * 104729) % 10000000)


def cuid(ui):
    return "KC-%06d" % (100000 + users[ui]["id"] * 37 % 900000)


def src_cols(a):
    if a[0] < 0:
        return "", ""
    return SOURCES[CAMPAIGNS[a[0]][1]], CAMPAIGNS[a[0]][0]


def app_id(plat):
    return "id1620000042" if plat else "co.kettleandco.teaclub"


rows = []
for i, u in enumerate(users):
    ms, cp = src_cols(u["a"])
    base = [afid(u["id"]), "install", ts(u["t"] + TZ),
            ["click", "impression"][u["a"][1]] if u["a"][0] >= 0 else "",
            ts(u["t"] + TZ - u["a"][2]) if u["a"][0] >= 0 else "", ms, cp,
            "ios" if u["plat"] else "android", "JP" if u["geo"] else "GB", "",
            ts(u["t"] - u["dl"]), "kettle_direct_apk" if u["oos"] else "", app_id(u["plat"]), "co.kettleandco.teaclub"]
    rows.append(base)
    if i in dup_inst:
        rows.append(list(base))
for r in rein:
    ms, cp = src_cols(r["a"])
    rows.append([afid(r["id"]), "reinstall", ts(r["t"] + TZ), "click" if r["a"][0] >= 0 else "",
                 ts(r["t"] + TZ - r["a"][2]) if r["a"][0] >= 0 else "", ms, cp,
                 "ios" if r["plat"] else "android", "JP" if r["geo"] else "GB", cuid(r["orig"]),
                 ts(r["t"] - r["dl"]), "", app_id(r["plat"]), "co.kettleandco.teaclub"])
rows.sort(key=lambda x: x[2])
with open(os.path.join(H, "data", "installs.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["appsflyer_id", "event_name", "install_time", "attributed_touch_type", "attributed_touch_time",
                "media_source", "campaign", "platform", "country_code", "customer_user_id", "device_download_time",
                "install_app_store", "app_id", "bundle_id"])
    w.writerows(rows)

CUR = ["GBP", "JPY", "USD"]


def gbp_delivered(r, c):
    if c == 0:
        return r
    if c == 1:
        return (2 * r + FX_JPY_PER_GBP) // (2 * FX_JPY_PER_GBP)
    return (r * FX_GBP_PER_USD_X10 + 5) // 10


with open(os.path.join(H, "data", "in_app_events.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["appsflyer_id", "event_time", "event_name", "event_value", "event_revenue", "event_revenue_currency",
                "event_revenue_gbp", "event_source", "install_time", "media_source", "campaign", "platform",
                "country_code", "customer_user_id"])
    for e in events:
        u = users[e[0]]
        ms, cp = src_cols(u["a"])
        val = {}
        if e[2] in (EV["af_purchase"], EV["af_subscribe"]):
            amt = e[3] / 100 if e[3] else None
            if amt is not None:
                val["af_revenue"] = int(amt) if amt == int(amt) else amt
                if e[4] != 2:
                    val["af_currency"] = CUR[e[4]]
            else:
                val["af_price"] = 18
            val["af_order_id"] = "KC%07d" % e[5]
            if e[2] == EV["af_purchase"]:
                val["af_quantity"] = 1
        w.writerow([afid(u["id"]), ts(e[1]), EVENTS[e[2]], json.dumps(val, separators=(",", ":")) if val else "",
                    ("%.2f" % (e[3] / 100)) if e[3] else "", CUR[e[4]] if e[3] else "",
                    ("%.2f" % (gbp_delivered(e[3], e[4]) / 100)) if e[3] else "", "S2S" if e[6] else "SDK",
                    ts(u["t"] + TZ), ms, cp, "ios" if u["plat"] else "android", "JP" if u["geo"] else "GB",
                    cuid(e[0]) if u["reg"] else ""])

with open(os.path.join(H, "data", "touches.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["appsflyer_id", "touch_type", "touch_time", "media_source", "campaign"])
    for u in users:
        for k, c, dt in u["touches"]:
            w.writerow([afid(u["id"]), ["click", "impression"][k], ts(u["t"] - dt), SOURCES[CAMPAIGNS[c][1]], CAMPAIGNS[c][0]])

with open(os.path.join(H, "data", "store_downloads.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["date_local", "store", "downloads"])
    for d in range(DAYS):
        day = (T0 + timedelta(days=d)).strftime("%Y-%m-%d")
        w.writerow([day, "google_play", store[0][d]])
        w.writerow([day, "app_store", store[1][d]])

with open(os.path.join(H, "data", "cost.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["date", "media_source", "campaign", "cost", "cost_currency", "clicks"])
    for c, (name, s, paid, geo) in enumerate(CAMPAIGNS):
        if not paid:
            continue
        for d in range(DAYS):
            if clicks[c][d] == 0 and (cost[c] is None or cost[c][d] == 0):
                continue
            w.writerow([(T0 + timedelta(days=d)).strftime("%Y-%m-%d"), SOURCES[s], name,
                        "" if cost[c] is None else "%.2f" % (cost[c][d] / 100), "" if cost[c] is None else "GBP", clicks[c][d]])

print("users", NU, "install rows", len(I["id"]), "touch rows", len(T["u"]), "event rows", len(E["u"]))
print("bytes", len(blob))
print("planted", json.dumps(planted, indent=1))
print("delivered by campaign", {(-1 if k < 0 else CAMPAIGNS[k][0]): v for k, v in sorted(delivered.items())})
