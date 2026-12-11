"""Print the bench canon in the exact formats the widget prints (pounds with 2 decimals, percentages with 1).
Output is pasted into official-course-map.md section 4 by build-map-canon; pages may quote ONLY these values.
Run: python3 materials/print-canon.py > materials/bench-canon.md"""
import bench_ref as B
D = B.load(); C = B.canon(D)
def gbp(p): return "n/a" if p is None else "£{:,.2f}".format(p / 100)
def gu(v): return "n/a" if v is None else "£%.2f" % v
def pc(v): return "n/a" if v is None else "%.1f%%" % v
def n(v): return "{:,}".format(v)
L = []
P = D["meta"]["planted"]
L.append("### 4.1 Rows delivered (constructed, seed %d)\n" % D["meta"]["seed"])
L.append("- %s install rows (%s unique installs + %s exact duplicates + %s reinstall rows), %s in-app event rows, %s touch rows." % (
    n(len(D["installs"]["id"])), n(D["meta"]["users"]), n(P["duplicate_installs"]), n(P["reinstalls"]), n(len(D["ev"]["u"])), n(len(D["touches"]["u"]))))
L.append("- Window 2026-08-01 to 2026-09-30 (61 days). App currency GBP, app time zone Europe/London (UTC+1 all window). Fixed constructed rates: 1 GBP = 190 JPY, 1 USD = 0.80 GBP.\n")
L.append("### 4.2 Stage 1 - Validate (found = planted on every counted check)\n")
L.append("| Check | Found | Planted | Note |\n|---|---|---|---|")
for c in C["validate"]["checks"]:
    L.append("| %s | %s | %s | %s |" % (c["label"], n(c["found"]), "-" if c["planted"] is None else n(c["planted"]), c["note"]))
L.append("\nClick-to-install time by media source (one row per install, default windows):\n")
L.append("| Media source | Installs | 10 s or less | Over 60 min | Over 5 h | Installs per 100 clicks | Flag |\n|---|---|---|---|---|---|---|")
for x in C["validate"]["ctit"]:
    L.append("| %s | %s | %s | %s | %s | %s | %s |" % (x["source"], n(x["installs"]), pc(x["short_share"]), pc(x["long_share"]), pc(x["very_long_share"]),
             "no paid clicks" if x["cvr"] is None else "%.2f" % x["cvr"], x["flag"] or "-"))
G = C["store"]
L.append("\nStore console against AppsFlyer: store downloads %s (Google Play %s, App Store %s) - never opened or not yet opened %s (planted %s) - reinstalls %s + downloaded before the window %s + out-of-store Android %s = AppsFlyer installs %s. Gap %s (%s of store downloads); %s of downloads opened inside the window.\n" % (
    n(G["store_downloads"]), n(G["by_store"][0]["downloads"]), n(G["by_store"][1]["downloads"]), n(G["never_launched"]), n(G["never_launched_planted"]), n(G["reinstalls"]),
    n(G["downloaded_before_window"]), n(G["out_of_store"]), n(G["appsflyer_installs"]), n(G["gap"]), pc(100.0 * G["gap"] / G["store_downloads"]), pc(G["launch_rate"])))
L.append("### 4.3 Stage 2 - the ladder (default levers: click lookback 7 days, view-through on)\n")
L.append("| Rung | Installs | Non-organic | Organic share | Revenue | eCPI | ROAS | ROI | ARPU | Day 1 | Day 7 | Day 30 |\n|---|---|---|---|---|---|---|---|---|---|---|---|")
def hrow(tag, h):
    return "| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (tag, n(h["installs"]), n(h["non_organic"]), pc(h["organic_share"]), gbp(h["revenue"]),
        gu(h["ecpi"]), pc(h["roas"]), pc(h["roi"]), gu(h["arpu"]), pc(h["ret1"]), pc(h["ret7"]), pc(h["ret30"]))
names = ["1. Raw rows as delivered", "2. Deduplicated", "3. Currency fixed", "4. Time zone aligned", "5. Flagged sources excluded"]
for i, r in enumerate(C["ladder"]):
    L.append(hrow(names[i], r["head"]))
L.append(hrow("Anti-lever (count every row, skip validation)", C["anti"]["head"]))
L.append("\nCost is %s on every rung (the campaign uk_creators_boost has no cost rows and is left out of eCPI, ROAS and ROI; the anti-lever treats it as free). Event rows counted: %s raw, %s after deduplication.\n" % (
    gbp(C["ladder"][4]["head"]["cost"]), n(C["ladder"][0]["head"]["event_rows"]), n(C["ladder"][1]["head"]["event_rows"])))
def stab(title, rows):
    L.append("%s\n" % title)
    L.append("| Media source | Installs | Cost | Revenue | eCPI | ROAS | ROI | ARPU | Day 7 | Notes |\n|---|---|---|---|---|---|---|---|---|---|")
    for a in rows:
        L.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (a["source"], n(a["installs"]), "-" if a["cost"] is None else gbp(a["cost"]), gbp(a["revenue"]), gu(a["ecpi"]),
                 pc(a["roas"]), pc(a["roi"]), gu(a["arpu"]), pc(a["ret7"]), " ".join(x for x in ["flagged" if a["flagged"] else "", "one campaign has no cost" if a["partial_cost"] else ""] if x)))
    L.append("")
stab("By media source, rung 1 (raw):", C["ladder"][0]["by_source"])
stab("By media source, anti-lever:", C["anti"]["by_source"])
stab("By media source, rung 4 (time zone aligned):", C["ladder"][3]["by_source"])
stab("By media source, rung 5 (flagged sources excluded):", C["ladder"][4]["by_source"])
L.append("By campaign, rung 5:\n\n| Campaign | Media source | Installs | Cost | Revenue | eCPI | ROAS |\n|---|---|---|---|---|---|---|")
for a in C["ladder"][4]["by_campaign"]:
    L.append("| %s | %s | %s | %s | %s | %s | %s |" % (a["campaign"], a["source"], n(a["installs"]), "no cost on file" if a["cost_missing"] else ("owned, no media cost" if a["cost"] is None else gbp(a["cost"])), gbp(a["revenue"]), gu(a["ecpi"]), pc(a["roas"])))
L.append("\nLTV view against activity view, rung 5:\n\n| Month | Media source | Cost | LTV revenue | Activity revenue | ROAS (LTV) | ROAS (activity) |\n|---|---|---|---|---|---|---|")
for a in C["ladder"][4]["monthly"]:
    L.append("| %s | %s | %s | %s | %s | %s | %s |" % (a["month"], a["source"], gbp(a["cost"]), gbp(a["ltv_revenue"]), gbp(a["activity_revenue"]), pc(a["roas_ltv"]), pc(a["roas_activity"])))
L.append("\n### 4.4 Break buttons (each on rung 5, alone)\n")
bn = {"cur_app": "Treat missing currency as app currency", "ev_date": "Group revenue by event date and call it LTV", "no_reattr": "Ignore the re-attribution window"}
for k, v in C["breaks"].items():
    h = v["result"]["head"]
    L.append("- **%s**: %d results change. Head: installs %s, organic share %s, revenue %s, eCPI %s, ROAS %s, ROI %s, ARPU %s, day 7 %s." % (bn[k], v["changed"], n(h["installs"]), pc(h["organic_share"]), gbp(h["revenue"]), gu(h["ecpi"]), pc(h["roas"]), pc(h["roi"]), gu(h["arpu"]), pc(h["ret7"])))
m = [a for a in C["breaks"]["ev_date"]["result"]["monthly"] if a["source"] == "all paid"]
L.append("  With the event-date break on, all-paid ROAS reported as LTV reads %s for 2026-08 and %s for 2026-09 (true LTV %s and %s)." % (pc(m[0]["roas_reported"]), pc(m[1]["roas_reported"]), pc(m[0]["roas_ltv"]), pc(m[1]["roas_ltv"])))
L.append("\n### 4.5 Levers (shown on rung 4, time zone aligned, so the two flagged sources are still in)\n")
L.append("| Setting | Non-organic | Organic share | eCPI | ROAS |\n|---|---|---|---|---|")
for k, h in C["levers"]["lookback"].items():
    L.append("| click lookback %s day%s, view-through on | %s | %s | %s | %s |" % (k, "" if k == "1" else "s", n(h["non_organic"]), pc(h["organic_share"]), gu(h["ecpi"]), pc(h["roas"])))
h = C["levers"]["vt_off"]
L.append("| click lookback 7 days, view-through off | %s | %s | %s | %s |" % (n(h["non_organic"]), pc(h["organic_share"]), gu(h["ecpi"]), pc(h["roas"])))
L.append("\nInstalls by media source as the lever moves (rung 4):\n\n| Media source | 1 day | 7 days (default) | 30 days | 7 days, view-through off |\n|---|---|---|---|---|")
base = C["ladder"][3]["by_source"]
for i, a in enumerate(base):
    L.append("| %s | %s | %s | %s | %s |" % (a["source"], n(C["levers"]["by_source_lb1"][i]["installs"]), n(a["installs"]), n(C["levers"]["by_source_lb30"][i]["installs"]), n(C["levers"]["by_source_vt_off"][i]["installs"])))
print("\n".join(L))
