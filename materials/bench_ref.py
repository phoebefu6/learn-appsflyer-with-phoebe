"""Python reference for the validation and metrics bench. Mirrors assets/appsflyer-bench.js line for line in
meaning; materials/compare-canon.py checks the two BY VALUE. Input: materials/kettle-rows.json (constructed).

Metric formulas are the ones AppsFlyer documents for the Cohort report (article 207040496, read 2026-12-10):
  eCPI = cost / attributions      ARPU = revenue / unique users      ROAS = revenue / cost * 100
  ROI = (revenue - cost) / cost * 100      retention day N = users who opened the app on day N / conversions * 100
The attribution lever is a labelled simplification: last click inside the click lookback window, else last
impression inside 24 hours when view-through is on, else organic.

Run: python3 materials/bench_ref.py            (prints the ladder)
     python3 materials/bench_ref.py --json     (everything compare-canon.py needs)
"""
import json, os, sys

H = os.path.dirname(os.path.abspath(__file__))
RUNGS = ["raw", "dedup", "currency", "timezone", "fraud"]
LONG_S, VERY_LONG_S, SHORT_S = 3600, 5 * 3600, 10
FLOOD_SHARE, HIJACK_SHARE, CVR_FLOOR = 50.0, 20.0, 0.5   # 50 and 0.5 are AppsFlyer's published benchmarks; 20 is our own rule


def load():
    return json.load(open(os.path.join(H, "kettle-rows.json")))


def div(a, b):
    return None if not b else a / b


def prep(D):
    if "_p" in D:
        return D["_p"]
    I = D["installs"]; n = len(I["id"])
    first, is_dup, seen = [0] * n, [False] * n, {}
    for r in range(n):
        k = (I["id"][r], I["t"][r])
        if k in seen:
            first[r], is_dup[r] = seen[k], True
        else:
            seen[k] = r; first[r] = r
    touches = {}
    T = D["touches"]
    for i in range(len(T["u"])):
        touches.setdefault(T["u"][i], []).append((T["kc"][i] // 10, T["kc"][i] % 10, T["dt"][i]))
    rein = {int(k): v for k, v in D["reinst"].items()}
    E = D["ev"]; m = len(E["u"])
    dup_order, seen_o = [False] * m, set()
    for i in range(m):
        o = E["o"][i]
        if o:
            if o in seen_o:
                dup_order[i] = True
            seen_o.add(o)
    D["_p"] = dict(n=n, first=first, is_dup=is_dup, touches=touches, rein=rein, m=m, dup_order=dup_order,
                   oos=set(D["oos"]))
    return D["_p"]


def attribute(D, tch, lookback, vt, excluded):
    best = None
    for k, c, dt in tch:
        if k == 0 and dt <= lookback * 86400 and D["campaigns"][c]["source"] not in excluded:
            if best is None or dt < best[2]:
                best = (c, 0, dt)
    if best is None and vt:
        for k, c, dt in tch:
            if k == 1 and dt <= 86400 and D["campaigns"][c]["source"] not in excluded:
                if best is None or dt < best[2]:
                    best = (c, 1, dt)
    return best if best else (-1, -1, 0)


def ctit_stats(D):
    """Click-to-install time per media source on one-row-per-install data at the default windows."""
    P = prep(D)
    S = [dict(source=s, clicks_installs=0, short=0, long=0, very_long=0) for s in D["sources"]]
    inst = [0] * len(D["sources"])
    for r in range(P["n"]):
        if P["is_dup"][r] or r in P["rein"]:
            continue
        c, k, dt = attribute(D, P["touches"].get(r, []), 7, True, ())
        if c < 0:
            continue
        s = D["campaigns"][c]["source"]
        inst[s] += 1
        if k == 0:
            S[s]["clicks_installs"] += 1
            S[s]["short"] += dt <= SHORT_S
            S[s]["long"] += dt > LONG_S
            S[s]["very_long"] += dt > VERY_LONG_S
    for s, x in enumerate(S):
        nn = x["clicks_installs"]
        x["installs"] = inst[s]
        x["short_share"] = div(100.0 * x["short"], nn)
        x["long_share"] = div(100.0 * x["long"], nn)
        x["very_long_share"] = div(100.0 * x["very_long"], nn)
        ck = sum(sum(D["clicks"][c]) for c in range(len(D["campaigns"])) if D["campaigns"][c]["source"] == s and D["clicks"][c])
        x["clicks"] = ck
        x["cvr"] = div(100.0 * inst[s], ck)
        x["flag"] = "click-flooding shape" if ((x["long_share"] or 0) > FLOOD_SHARE and x["cvr"] is not None and x["cvr"] < CVR_FLOOR) else (
            "hijack-style spike" if (x["short_share"] or 0) >= HIJACK_SHARE else "")
    return S


def flagged(D):
    return [i for i, x in enumerate(ctit_stats(D)) if x["flag"]]


def pence(D, r, cur, geo, rung, cur_app):
    j = D["meta"]["fx"]["jpy_per_gbp"]
    if cur == 0:
        return r
    if cur == 1:
        return (2 * r + j) // (2 * j)
    if rung >= 2:
        if cur_app or geo == 0:
            return r
        return (2 * r + j) // (2 * j)
    return (r * D["meta"]["fx"]["gbp_per_usd_x10"] + 5) // 10


def compute(D, rung=4, lookback=7, vt=True, cur_app=False, ev_date=False, no_reattr=False, anti=False):
    P = prep(D); I = D["installs"]; E = D["ev"]; n = P["n"]; days = D["meta"]["days"]
    cost_zero = False
    if anti:
        rung, cost_zero = 0, True
    shift = D["meta"]["tz_offset_s"] if rung >= 3 else 0
    excl = set(flagged(D)) if rung >= 4 else set()
    NC, NS = len(D["campaigns"]), len(D["sources"])
    counted, camp, day = [True] * n, [-1] * n, [0] * n
    for r in range(n):
        if rung >= 1 and (P["is_dup"][r] or (r in P["rein"] and not no_reattr)):
            counted[r] = False
        day[r] = (I["t"][r] - shift) // 86400
        if r in P["rein"]:
            c = P["rein"][r][1]
            camp[r] = -1 if (c >= 0 and D["campaigns"][c]["source"] in excl) else c
        else:
            camp[r] = attribute(D, P["touches"].get(P["first"][r], []), lookback, vt, excl)[0]
    # revenue per user (first row of an appsflyer_id), and per event day
    rev_user = [0] * n
    ev_rows = 0
    ev_month = [[0, 0] for _ in range(n)]
    for i in range(P["m"]):
        if rung >= 1 and P["dup_order"][i]:
            continue
        ev_rows += 1
        if not E["r"][i]:
            continue
        u = E["u"][i]
        p = pence(D, E["r"][i], E["c"][i], I["pg"][u] % 2, rung, cur_app)
        rev_user[u] += p
        ev_month[u][0 if E["t"][i] // 86400 <= 30 else 1] += p

    def has_cost(c):
        return c >= 0 and D["campaigns"][c]["paid"] == 1 and (D["cost"][c] is not None or cost_zero)

    def cost_of(c, lo=0, hi=None):
        if D["cost"][c] is None:
            return 0
        return sum(D["cost"][c][lo:(days if hi is None else hi)])

    def active(r, d):
        if d < 0 or d >= days:
            return False
        return bool((I["a0"][r] >> d) & 1) if d < 30 else bool((I["a1"][r] >> (d - 30)) & 1)

    def agg(rows):
        a = dict(installs=len(rows), revenue=sum(rev_user[P["first"][r]] for r in rows))
        for N in (1, 7, 30):
            el = [r for r in rows if 0 <= day[r] and day[r] + N < days]
            a["ret%d" % N] = div(100.0 * sum(1 for r in el if active(r, day[r] + N)), len(el))
        a["arpu"] = div(a["revenue"] / 100.0, a["installs"])
        return a

    rows_all = [r for r in range(n) if counted[r]]
    by_c = []
    for c in range(NC):
        rows = [r for r in rows_all if camp[r] == c]
        a = agg(rows)
        a["campaign"] = D["campaigns"][c]["name"]; a["source"] = D["sources"][D["campaigns"][c]["source"]]
        a["paid"] = D["campaigns"][c]["paid"]
        a["cost_missing"] = bool(D["campaigns"][c]["paid"] and D["cost"][c] is None)
        if has_cost(c):
            a["cost"] = cost_of(c)
            a["ecpi"] = div(a["cost"] / 100.0, a["installs"])
            a["roas"] = div(100.0 * a["revenue"], a["cost"])
            a["roi"] = div(100.0 * (a["revenue"] - a["cost"]), a["cost"])
        else:
            a["cost"] = a["ecpi"] = a["roas"] = a["roi"] = None
        by_c.append(a)
    by_s = []
    for s in range(NS + 1):
        if s < NS:
            rows = [r for r in rows_all if camp[r] >= 0 and D["campaigns"][camp[r]]["source"] == s]
            cs = [c for c in range(NC) if D["campaigns"][c]["source"] == s]
            name = D["sources"][s]
        else:
            rows = [r for r in rows_all if camp[r] < 0]; cs = []; name = "organic"
        a = agg(rows); a["source"] = name
        costed = [c for c in cs if has_cost(c)]
        a["partial_cost"] = any(D["campaigns"][c]["paid"] and not has_cost(c) for c in cs)
        a["flagged"] = s in excl
        if costed:
            crow = [r for r in rows if camp[r] in costed]
            a["cost"] = sum(cost_of(c) for c in costed)
            crev = sum(rev_user[P["first"][r]] for r in crow)
            a["ecpi"] = div(a["cost"] / 100.0, len(crow))
            a["roas"] = div(100.0 * crev, a["cost"])
            a["roi"] = div(100.0 * (crev - a["cost"]), a["cost"])
        else:
            a["cost"] = a["ecpi"] = a["roas"] = a["roi"] = None
        by_s.append(a)
    head = agg(rows_all)
    head["install_rows"] = n; head["event_rows"] = ev_rows
    org = sum(1 for r in rows_all if camp[r] < 0)
    head["non_organic"] = head["installs"] - org
    head["organic_share"] = div(100.0 * org, head["installs"])
    costed = [c for c in range(NC) if has_cost(c)]
    crow = [r for r in rows_all if camp[r] in costed]
    head["cost"] = sum(cost_of(c) for c in costed)
    head["paid_revenue"] = sum(rev_user[P["first"][r]] for r in crow)
    head["ecpi"] = div(head["cost"] / 100.0, len(crow))
    head["roas"] = div(100.0 * head["paid_revenue"], head["cost"])
    head["roi"] = div(100.0 * (head["paid_revenue"] - head["cost"]), head["cost"])
    # LTV view (grouped by install month) against activity view (grouped by event month), per source
    monthly = []
    for mi, (lo, hi) in enumerate(((0, 31), (31, days))):
        for s in list(range(NS)) + [-1]:
            cs = [c for c in costed if s < 0 or D["campaigns"][c]["source"] == s]
            if not cs:
                continue
            crow_s = [r for r in rows_all if camp[r] in cs]
            cost = sum(cost_of(c, lo, hi) for c in cs)
            ltv = sum(rev_user[P["first"][r]] for r in crow_s if lo <= day[r] < hi)
            act = sum(ev_month[P["first"][r]][mi] for r in crow_s)
            monthly.append(dict(month=["2026-08", "2026-09"][mi], source="all paid" if s < 0 else D["sources"][s], cost=cost,
                                ltv_revenue=ltv, activity_revenue=act, roas_ltv=div(100.0 * ltv, cost),
                                roas_activity=div(100.0 * act, cost),
                                roas_reported=div(100.0 * (act if ev_date else ltv), cost)))
    return dict(rung=RUNGS[rung], lookback=lookback, vt=vt, head=head, by_source=by_s, by_campaign=by_c,
                monthly=monthly, flagged=[D["sources"][s] for s in sorted(excl)])


def validate(D):
    P = prep(D); I = D["installs"]; E = D["ev"]; pl = D["meta"]["planted"]; tz = D["meta"]["tz_offset_s"]
    out = []

    def add(cid, label, found, planted, note=""):
        out.append(dict(id=cid, label=label, found=found, planted=planted, note=note))

    add("dup_installs", "Duplicate install rows (same appsflyer_id and install_time)", sum(P["is_dup"]), pl["duplicate_installs"])
    add("dup_orders", "Duplicate purchase rows (same af_order_id)", sum(P["dup_order"]), pl["duplicate_orders"])
    mc = [i for i in range(P["m"]) if E["c"][i] == 2]
    add("missing_currency", "Revenue rows tagged USD (no af_currency sent)", len(mc), pl["missing_currency"],
        "%d from Japan, %d from the UK" % (sum(1 for i in mc if I["pg"][E["u"][i]] % 2 == 1), sum(1 for i in mc if I["pg"][E["u"][i]] % 2 == 0)))
    add("non_app_currency", "Revenue rows in JPY (not the app currency)", sum(1 for i in range(P["m"]) if E["c"][i] == 1 and E["r"][i]), pl["non_app_currency_rows"])
    add("price_only", "af_purchase rows with no af_revenue", sum(1 for i in range(P["m"]) if E["n"][i] == 4 and not E["r"][i]), pl["price_only_purchases"])
    add("non_plan", "Event rows whose name is not in the event plan", sum(1 for x in E["n"] if x >= D["plan"]), pl["non_plan_event_rows"])
    neg = sum(1 for i in range(P["m"]) if E["t"][i] < I["t"][E["u"][i]])
    neg_after = sum(1 for i in range(P["m"]) if E["t"][i] < I["t"][E["u"][i]] - tz)
    add("tz_events_before_install", "Events stamped before their own install", neg, pl["events_before_install"],
        "%d remain once installs are moved to UTC" % neg_after)
    add("tz_day_drift", "Install rows whose calendar day changes when moved to UTC",
        sum(1 for r in range(P["n"]) if not P["is_dup"][r] and I["t"][r] // 86400 != (I["t"][r] - tz) // 86400), pl["install_day_drift"])
    ok = 0
    for r, v in P["rein"].items():
        gap = I["t"][r] - I["t"][v[0]]
        ok += 0 < gap <= D["meta"]["reattribution_days"] * 86400
    add("reinstalls", "Reinstall rows inside the re-attribution window", ok, pl["reinstalls"])
    st = ctit_stats(D)
    for x in st:
        if x["flag"] == "click-flooding shape":
            add("flood", "Installs on the source with the click-flooding shape (%s)" % x["source"], x["installs"], None,
                "%d planted flooded installs plus the source's genuine ones" % pl["flooded_installs"])
        if x["flag"] == "hijack-style spike":
            add("hijack", "Installs 10 seconds or less from click (%s)" % x["source"], x["short"], pl["hijacked_installs"])
    add("missing_cost", "Paid campaigns with no cost rows", sum(1 for c in range(len(D["campaigns"])) if D["campaigns"][c]["paid"] and D["cost"][c] is None), 1,
        pl["missing_cost_campaign"])
    return dict(checks=out, ctit=st)


def store_gap(D):
    """Store downloads against AppsFlyer installs over the whole window, split into documented causes."""
    P = prep(D); I = D["installs"]; tz = D["meta"]["tz_offset_s"]; pl = D["meta"]["planted"]
    uniq = [r for r in range(P["n"]) if not P["is_dup"][r] and r not in P["rein"]]
    S = sum(sum(x) for x in D["store"])
    af = len(uniq)
    oos = sum(1 for r in uniq if r in P["oos"])
    # device_download_time is UTC; the store counts by local day. Installs in the window downloaded before it:
    before = sum(1 for r in uniq if r not in P["oos"] and (I["t"][r] - I["dl"][r]) // 86400 < 0)
    rein = len(P["rein"])
    never = S - (af - oos - before) - rein
    return dict(store_downloads=S, appsflyer_installs=af, gap=S - af, never_launched=never,
                never_launched_planted=pl["never_launched_downloads"], reinstalls=rein, downloaded_before_window=before,
                out_of_store=oos, launch_rate=div(100.0 * (S - never), S),
                by_store=[dict(store=n, downloads=sum(D["store"][p]), appsflyer_installs=sum(1 for r in uniq if I["pg"][r] // 2 == p))
                          for p, n in enumerate(["Google Play", "App Store"])])


def cells(res):
    out = {}
    for k, v in res["head"].items():
        out["head." + k] = v
    for a in res["by_source"]:
        for k in ("installs", "revenue", "cost", "ecpi", "roas", "roi", "arpu", "ret1", "ret7", "ret30"):
            out["source.%s.%s" % (a["source"], k)] = a[k]
    for a in res["monthly"]:
        out["month.%s.%s.roas_reported" % (a["month"], a["source"])] = a["roas_reported"]
    return out


def changed(a, b):
    ca, cb = cells(a), cells(b)
    return sum(1 for k in ca if not (ca[k] == cb[k] or (ca[k] is not None and cb[k] is not None and abs(ca[k] - cb[k]) < 1e-9)))


def canon(D):
    out = dict(validate=validate(D), store=store_gap(D), ladder=[compute(D, rung=i) for i in range(5)])
    out["anti"] = compute(D, anti=True)
    base = compute(D, rung=4)
    out["breaks"] = {}
    for k in ("cur_app", "ev_date", "no_reattr"):
        r = compute(D, rung=4, **{k: True})
        out["breaks"][k] = dict(result=r, changed=changed(base, r))
    out["levers"] = dict(
        lookback={str(L): compute(D, rung=3, lookback=L)["head"] for L in (1, 3, 7, 14, 30)},
        vt_off=compute(D, rung=3, vt=False)["head"],
        by_source_lb1=compute(D, rung=3, lookback=1)["by_source"],
        by_source_lb30=compute(D, rung=3, lookback=30)["by_source"],
        by_source_vt_off=compute(D, rung=3, vt=False)["by_source"])
    return out


def fmt(v, d=2):
    return "n/a" if v is None else ("%." + str(d) + "f") % v


if __name__ == "__main__":
    D = load()
    C = canon(D)
    if "--json" in sys.argv:
        print(json.dumps(C)); sys.exit(0)
    for c in C["validate"]["checks"]:
        print("CHECK %-62s found %5s planted %5s  %s" % (c["label"], c["found"], c["planted"], c["note"]))
    for x in C["validate"]["ctit"]:
        print("CTIT %-18s installs %4d click-attributed %4d  <10s %s%%  >60min %s%%  >5h %s%%  CVR %s%%  %s" % (
            x["source"], x["installs"], x["clicks_installs"], fmt(x["short_share"], 1), fmt(x["long_share"], 1),
            fmt(x["very_long_share"], 1), fmt(x["cvr"], 2), x["flag"]))
    print("STORE", {k: v for k, v in C["store"].items() if k != "by_store"}, C["store"]["by_store"])
    def line(tag, r):
        h = r["head"]
        print("%-10s installs %4d non-organic %4d organic %s%% revenue %9.2f paid-rev %9.2f cost %8.2f eCPI %s ROAS %s%% ROI %s%% ARPU %s D1 %s D7 %s D30 %s" % (
            tag, h["installs"], h["non_organic"], fmt(h["organic_share"], 1), h["revenue"] / 100, h["paid_revenue"] / 100, h["cost"] / 100,
            fmt(h["ecpi"]), fmt(h["roas"], 1), fmt(h["roi"], 1), fmt(h["arpu"]), fmt(h["ret1"], 1), fmt(h["ret7"], 1), fmt(h["ret30"], 1)))
    for r in C["ladder"]:
        line(r["rung"], r)
    line("ANTI", C["anti"])
    for k, v in C["breaks"].items():
        line("BRK " + k, v["result"]); print("   changed cells:", v["changed"])
    for tag, r in (("raw", C["ladder"][0]), ("anti", C["anti"]), ("timezone", C["ladder"][3]), ("fraud", C["ladder"][4])):
        for a in r["by_source"]:
            print("  %-8s %-18s installs %4d rev %9.2f cost %s eCPI %s ROAS %s%% ARPU %s D7 %s %s%s" % (
                tag, a["source"], a["installs"], a["revenue"] / 100, fmt(None if a["cost"] is None else a["cost"] / 100),
                fmt(a["ecpi"]), fmt(a["roas"], 1), fmt(a["arpu"]), fmt(a["ret7"], 1), "PARTIAL-COST " if a["partial_cost"] else "", "FLAGGED" if a["flagged"] else ""))
    for a in C["ladder"][4]["by_campaign"]:
        print("  camp %-26s installs %4d rev %9.2f cost %s ROAS %s%%" % (a["campaign"], a["installs"], a["revenue"] / 100, fmt(None if a["cost"] is None else a["cost"] / 100), fmt(a["roas"], 1)))
    for a in C["ladder"][4]["monthly"]:
        print("  month %s %-18s cost %8.2f LTV rev %9.2f activity rev %9.2f ROAS ltv %s%% activity %s%%" % (
            a["month"], a["source"], a["cost"] / 100, a["ltv_revenue"] / 100, a["activity_revenue"] / 100, fmt(a["roas_ltv"], 1), fmt(a["roas_activity"], 1)))
    for L, h in C["levers"]["lookback"].items():
        print("  lookback %2s d: non-organic %4d organic %s%% eCPI %s ROAS %s%%" % (L, h["non_organic"], fmt(h["organic_share"], 1), fmt(h["ecpi"]), fmt(h["roas"], 1)))
    h = C["levers"]["vt_off"]; print("  view-through off: non-organic %4d organic %s%%" % (h["non_organic"], fmt(h["organic_share"], 1)))
