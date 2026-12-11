/* learn-appsflyer-with-phoebe - the validation and metrics bench (one chained engine + its three widgets).
   Rows are CONSTRUCTED for Kettle & Co (assets/appsflyer-bench-data.js). The engine mirrors
   materials/bench_ref.py; materials/compare-canon.py checks the two by value.
   Metric formulas follow AppsFlyer's Cohort report documentation (article 207040496, read 2026-12-10):
   eCPI = cost / attributions, ARPU = revenue / unique users, ROAS = revenue / cost * 100,
   ROI = (revenue - cost) / cost * 100, retention day N = users who opened the app on day N / conversions * 100.
   The attribution lever is a labelled simplification: last click inside the click lookback window, else the
   last impression inside 24 hours when view-through is on, else organic. */
(function (root) {
  "use strict";
  var RUNGS = ["raw", "dedup", "currency", "timezone", "fraud"];
  var RUNG_LABEL = {
    raw: "Raw rows as delivered",
    dedup: "Deduplicated",
    currency: "Currency fixed",
    timezone: "Time zone aligned",
    fraud: "Flagged sources excluded"
  };
  var RUNG_DOC = {
    raw: "every install row and every event row counted, revenue joined on appsflyer_id",
    dedup: "one row per install, one row per order, reinstall rows set aside",
    currency: "USD-tagged rows re-read in the currency of the buyer's country",
    timezone: "install times moved from the app time zone to UTC, like the events",
    fraud: "installs re-attributed without the two flagged sources' touches"
  };
  var LONG_S = 3600, VERY_LONG_S = 5 * 3600, SHORT_S = 10;
  var FLOOD_SHARE = 50, HIJACK_SHARE = 20, CVR_FLOOR = 0.5;

  function div(a, b) { return b ? a / b : null; }

  function prep(D) {
    if (D._p) return D._p;
    var I = D.installs, n = I.id.length, first = [], isDup = [], seen = {}, r, k;
    for (r = 0; r < n; r++) {
      k = I.id[r] + "|" + I.t[r];
      if (seen.hasOwnProperty(k)) { first.push(seen[k]); isDup.push(true); }
      else { seen[k] = r; first.push(r); isDup.push(false); }
    }
    var touches = {}, T = D.touches, i;
    for (i = 0; i < T.u.length; i++) {
      (touches[T.u[i]] = touches[T.u[i]] || []).push([Math.floor(T.kc[i] / 10), T.kc[i] % 10, T.dt[i]]);
    }
    var rein = {};
    Object.keys(D.reinst).forEach(function (key) { rein[parseInt(key, 10)] = D.reinst[key]; });
    var E = D.ev, m = E.u.length, dupOrder = [], seenO = {};
    for (i = 0; i < m; i++) {
      var o = E.o[i], d = false;
      if (o) { if (seenO[o]) d = true; seenO[o] = 1; }
      dupOrder.push(d);
    }
    var oos = {};
    D.oos.forEach(function (x) { oos[x] = 1; });
    D._p = { n: n, first: first, isDup: isDup, touches: touches, rein: rein, m: m, dupOrder: dupOrder, oos: oos };
    return D._p;
  }

  function attribute(D, tch, lookback, vt, excl) {
    var best = null, i, t;
    for (i = 0; i < tch.length; i++) {
      t = tch[i];
      if (t[0] === 0 && t[2] <= lookback * 86400 && !excl[D.campaigns[t[1]].source]) {
        if (best === null || t[2] < best[2]) best = [t[1], 0, t[2]];
      }
    }
    if (best === null && vt) {
      for (i = 0; i < tch.length; i++) {
        t = tch[i];
        if (t[0] === 1 && t[2] <= 86400 && !excl[D.campaigns[t[1]].source]) {
          if (best === null || t[2] < best[2]) best = [t[1], 1, t[2]];
        }
      }
    }
    return best || [-1, -1, 0];
  }

  function sum(a) { var s = 0; for (var i = 0; i < a.length; i++) s += a[i]; return s; }

  function ctitStats(D) {
    var P = prep(D), S = [], inst = [], r, s;
    D.sources.forEach(function (name) { S.push({ source: name, clicks_installs: 0, short: 0, long: 0, very_long: 0 }); inst.push(0); });
    for (r = 0; r < P.n; r++) {
      if (P.isDup[r] || P.rein.hasOwnProperty(r)) continue;
      var a = attribute(D, P.touches[r] || [], 7, true, {});
      if (a[0] < 0) continue;
      s = D.campaigns[a[0]].source;
      inst[s] += 1;
      if (a[1] === 0) {
        S[s].clicks_installs += 1;
        if (a[2] <= SHORT_S) S[s].short += 1;
        if (a[2] > LONG_S) S[s].long += 1;
        if (a[2] > VERY_LONG_S) S[s].very_long += 1;
      }
    }
    S.forEach(function (x, si) {
      var nn = x.clicks_installs, ck = 0;
      x.installs = inst[si];
      x.short_share = div(100 * x.short, nn);
      x.long_share = div(100 * x.long, nn);
      x.very_long_share = div(100 * x.very_long, nn);
      D.campaigns.forEach(function (c, ci) { if (c.source === si && D.clicks[ci]) ck += sum(D.clicks[ci]); });
      x.clicks = ck;
      x.cvr = div(100 * inst[si], ck);
      x.flag = ((x.long_share || 0) > FLOOD_SHARE && x.cvr !== null && x.cvr < CVR_FLOOR) ? "click-flooding shape"
        : ((x.short_share || 0) >= HIJACK_SHARE ? "hijack-style spike" : "");
    });
    return S;
  }

  function flagged(D) {
    var out = [];
    ctitStats(D).forEach(function (x, i) { if (x.flag) out.push(i); });
    return out;
  }

  function pence(D, r, cur, geo, rung, curApp) {
    var j = D.meta.fx.jpy_per_gbp;
    if (cur === 0) return r;
    if (cur === 1) return Math.floor((2 * r + j) / (2 * j));
    if (rung >= 2) {
      if (curApp || geo === 0) return r;
      return Math.floor((2 * r + j) / (2 * j));
    }
    return Math.floor((r * D.meta.fx.gbp_per_usd_x10 + 5) / 10);
  }

  function compute(D, o) {
    o = o || {};
    var rung = o.rung === undefined ? 4 : o.rung;
    var lookback = o.lookback === undefined ? 7 : o.lookback;
    var vt = o.vt === undefined ? true : !!o.vt;
    var curApp = !!o.cur_app, evDate = !!o.ev_date, noReattr = !!o.no_reattr, costZero = false;
    if (o.anti) { rung = 0; costZero = true; }
    var P = prep(D), I = D.installs, E = D.ev, n = P.n, days = D.meta.days;
    var shift = rung >= 3 ? D.meta.tz_offset_s : 0;
    var excl = {}, exclList = [];
    if (rung >= 4) { exclList = flagged(D); exclList.forEach(function (s) { excl[s] = 1; }); }
    var NC = D.campaigns.length, NS = D.sources.length;
    var counted = [], camp = [], day = [], r, c, i;
    for (r = 0; r < n; r++) {
      var isRe = P.rein.hasOwnProperty(r);
      counted.push(!(rung >= 1 && (P.isDup[r] || (isRe && !noReattr))));
      day.push(Math.floor((I.t[r] - shift) / 86400));
      if (isRe) {
        c = P.rein[r][1];
        camp.push((c >= 0 && excl[D.campaigns[c].source]) ? -1 : c);
      } else {
        camp.push(attribute(D, P.touches[P.first[r]] || [], lookback, vt, excl)[0]);
      }
    }
    var revUser = [], evMonth = [], evRows = 0;
    for (r = 0; r < n; r++) { revUser.push(0); evMonth.push([0, 0]); }
    for (i = 0; i < P.m; i++) {
      if (rung >= 1 && P.dupOrder[i]) continue;
      evRows += 1;
      if (!E.r[i]) continue;
      var u = E.u[i];
      var p = pence(D, E.r[i], E.c[i], I.pg[u] % 2, rung, curApp);
      revUser[u] += p;
      evMonth[u][Math.floor(E.t[i] / 86400) <= 30 ? 0 : 1] += p;
    }
    function hasCost(ci) { return ci >= 0 && D.campaigns[ci].paid === 1 && (D.cost[ci] !== null || costZero); }
    function costOf(ci, lo, hi) {
      if (D.cost[ci] === null) return 0;
      var s = 0, d;
      for (d = lo || 0; d < (hi === undefined ? days : hi); d++) s += D.cost[ci][d];
      return s;
    }
    function active(row, d) {
      if (d < 0 || d >= days) return false;
      return d < 30 ? ((I.a0[row] >> d) & 1) === 1 : ((I.a1[row] >> (d - 30)) & 1) === 1;
    }
    function rev(rows) { var s = 0; for (var k = 0; k < rows.length; k++) s += revUser[P.first[rows[k]]]; return s; }
    function agg(rows) {
      var a = { installs: rows.length, revenue: rev(rows) };
      [1, 7, 30].forEach(function (N) {
        var el = 0, act = 0;
        rows.forEach(function (row) {
          if (day[row] >= 0 && day[row] + N < days) { el += 1; if (active(row, day[row] + N)) act += 1; }
        });
        a["ret" + N] = div(100 * act, el);
      });
      a.arpu = div(a.revenue / 100, a.installs);
      return a;
    }
    var rowsAll = [];
    for (r = 0; r < n; r++) if (counted[r]) rowsAll.push(r);
    var byC = [];
    for (c = 0; c < NC; c++) {
      var rowsC = rowsAll.filter(function (row) { return camp[row] === c; });
      var a = agg(rowsC);
      a.campaign = D.campaigns[c].name; a.source = D.sources[D.campaigns[c].source]; a.paid = D.campaigns[c].paid;
      a.cost_missing = !!(D.campaigns[c].paid && D.cost[c] === null);
      if (hasCost(c)) {
        a.cost = costOf(c);
        a.ecpi = div(a.cost / 100, a.installs);
        a.roas = div(100 * a.revenue, a.cost);
        a.roi = div(100 * (a.revenue - a.cost), a.cost);
      } else { a.cost = a.ecpi = a.roas = a.roi = null; }
      byC.push(a);
    }
    var byS = [];
    for (var s = 0; s <= NS; s++) {
      var rowsS, cs = [], name;
      if (s < NS) {
        rowsS = rowsAll.filter(function (row) { return camp[row] >= 0 && D.campaigns[camp[row]].source === s; });
        for (c = 0; c < NC; c++) if (D.campaigns[c].source === s) cs.push(c);
        name = D.sources[s];
      } else {
        rowsS = rowsAll.filter(function (row) { return camp[row] < 0; }); name = "organic";
      }
      var b = agg(rowsS); b.source = name;
      var costedS = cs.filter(hasCost);
      b.partial_cost = cs.some(function (ci) { return D.campaigns[ci].paid && !hasCost(ci); });
      b.flagged = s < NS && !!excl[s];
      if (costedS.length) {
        var crow = rowsS.filter(function (row) { return costedS.indexOf(camp[row]) >= 0; });
        b.cost = 0; costedS.forEach(function (ci) { b.cost += costOf(ci); });
        var crev = rev(crow);
        b.ecpi = div(b.cost / 100, crow.length);
        b.roas = div(100 * crev, b.cost);
        b.roi = div(100 * (crev - b.cost), b.cost);
      } else { b.cost = b.ecpi = b.roas = b.roi = null; }
      byS.push(b);
    }
    var head = agg(rowsAll);
    head.install_rows = n; head.event_rows = evRows;
    var org = rowsAll.filter(function (row) { return camp[row] < 0; }).length;
    head.non_organic = head.installs - org;
    head.organic_share = div(100 * org, head.installs);
    var costed = [];
    for (c = 0; c < NC; c++) if (hasCost(c)) costed.push(c);
    var crowAll = rowsAll.filter(function (row) { return costed.indexOf(camp[row]) >= 0; });
    head.cost = 0; costed.forEach(function (ci) { head.cost += costOf(ci); });
    head.paid_revenue = rev(crowAll);
    head.ecpi = div(head.cost / 100, crowAll.length);
    head.roas = div(100 * head.paid_revenue, head.cost);
    head.roi = div(100 * (head.paid_revenue - head.cost), head.cost);
    var monthly = [];
    [[0, 31], [31, days]].forEach(function (span, mi) {
      var list = [];
      for (var si = 0; si < NS; si++) list.push(si);
      list.push(-1);
      list.forEach(function (si) {
        var csm = costed.filter(function (ci) { return si < 0 || D.campaigns[ci].source === si; });
        if (!csm.length) return;
        var rows = rowsAll.filter(function (row) { return csm.indexOf(camp[row]) >= 0; });
        var cost = 0, ltv = 0, act = 0;
        csm.forEach(function (ci) { cost += costOf(ci, span[0], span[1]); });
        rows.forEach(function (row) {
          if (day[row] >= span[0] && day[row] < span[1]) ltv += revUser[P.first[row]];
          act += evMonth[P.first[row]][mi];
        });
        monthly.push({
          month: ["2026-08", "2026-09"][mi], source: si < 0 ? "all paid" : D.sources[si], cost: cost,
          ltv_revenue: ltv, activity_revenue: act, roas_ltv: div(100 * ltv, cost), roas_activity: div(100 * act, cost),
          roas_reported: div(100 * (evDate ? act : ltv), cost)
        });
      });
    });
    return {
      rung: RUNGS[rung], lookback: lookback, vt: vt, head: head, by_source: byS, by_campaign: byC, monthly: monthly,
      flagged: exclList.map(function (si) { return D.sources[si]; })
    };
  }

  function validate(D) {
    var P = prep(D), I = D.installs, E = D.ev, pl = D.meta.planted, tz = D.meta.tz_offset_s, out = [], i, r;
    function add(id, label, found, planted, note) { out.push({ id: id, label: label, found: found, planted: planted, note: note || "" }); }
    add("dup_installs", "Duplicate install rows (same appsflyer_id and install_time)", P.isDup.filter(Boolean).length, pl.duplicate_installs);
    add("dup_orders", "Duplicate purchase rows (same af_order_id)", P.dupOrder.filter(Boolean).length, pl.duplicate_orders);
    var mc = 0, mcJp = 0, jpy = 0, po = 0, np = 0, neg = 0, negAfter = 0;
    for (i = 0; i < P.m; i++) {
      if (E.c[i] === 2) { mc += 1; if (I.pg[E.u[i]] % 2 === 1) mcJp += 1; }
      if (E.c[i] === 1 && E.r[i]) jpy += 1;
      if (E.n[i] === 4 && !E.r[i]) po += 1;
      if (E.n[i] >= D.plan) np += 1;
      if (E.t[i] < I.t[E.u[i]]) neg += 1;
      if (E.t[i] < I.t[E.u[i]] - tz) negAfter += 1;
    }
    add("missing_currency", "Revenue rows tagged USD (no af_currency sent)", mc, pl.missing_currency, mcJp + " from Japan, " + (mc - mcJp) + " from the UK");
    add("non_app_currency", "Revenue rows in JPY (not the app currency)", jpy, pl.non_app_currency_rows);
    add("price_only", "af_purchase rows with no af_revenue", po, pl.price_only_purchases);
    add("non_plan", "Event rows whose name is not in the event plan", np, pl.non_plan_event_rows);
    add("tz_events_before_install", "Events stamped before their own install", neg, pl.events_before_install, negAfter + " remain once installs are moved to UTC");
    var drift = 0;
    for (r = 0; r < P.n; r++) if (!P.isDup[r] && Math.floor(I.t[r] / 86400) !== Math.floor((I.t[r] - tz) / 86400)) drift += 1;
    add("tz_day_drift", "Install rows whose calendar day changes when moved to UTC", drift, pl.install_day_drift);
    var ok = 0;
    Object.keys(P.rein).forEach(function (key) {
      var gap = I.t[key] - I.t[P.rein[key][0]];
      if (gap > 0 && gap <= D.meta.reattribution_days * 86400) ok += 1;
    });
    add("reinstalls", "Reinstall rows inside the re-attribution window", ok, pl.reinstalls);
    var st = ctitStats(D);
    st.forEach(function (x) {
      if (x.flag === "click-flooding shape") add("flood", "Installs on the source with the click-flooding shape (" + x.source + ")", x.installs, null, pl.flooded_installs + " planted flooded installs plus the source's genuine ones");
      if (x.flag === "hijack-style spike") add("hijack", "Installs 10 seconds or less from click (" + x.source + ")", x.short, pl.hijacked_installs);
    });
    var miss = 0;
    D.campaigns.forEach(function (c, ci) { if (c.paid && D.cost[ci] === null) miss += 1; });
    add("missing_cost", "Paid campaigns with no cost rows", miss, 1, pl.missing_cost_campaign);
    return { checks: out, ctit: st };
  }

  function storeGap(D) {
    var P = prep(D), I = D.installs, pl = D.meta.planted, uniq = [], r;
    for (r = 0; r < P.n; r++) if (!P.isDup[r] && !P.rein.hasOwnProperty(r)) uniq.push(r);
    var S = sum(D.store[0]) + sum(D.store[1]), af = uniq.length, oos = 0, before = 0;
    uniq.forEach(function (row) {
      if (P.oos[row]) oos += 1;
      else if (Math.floor((I.t[row] - I.dl[row]) / 86400) < 0) before += 1;
    });
    var rein = Object.keys(P.rein).length;
    var never = S - (af - oos - before) - rein;
    return {
      store_downloads: S, appsflyer_installs: af, gap: S - af, never_launched: never,
      never_launched_planted: pl.never_launched_downloads, reinstalls: rein, downloaded_before_window: before,
      out_of_store: oos, launch_rate: div(100 * (S - never), S),
      by_store: ["Google Play", "App Store"].map(function (name, p) {
        return { store: name, downloads: sum(D.store[p]), appsflyer_installs: uniq.filter(function (row) { return Math.floor(I.pg[row] / 2) === p; }).length };
      })
    };
  }

  var CELL_KEYS = ["installs", "revenue", "cost", "ecpi", "roas", "roi", "arpu", "ret1", "ret7", "ret30"];
  function cells(res) {
    var out = {};
    Object.keys(res.head).forEach(function (k) { out["head." + k] = res.head[k]; });
    res.by_source.forEach(function (a) { CELL_KEYS.forEach(function (k) { out["source." + a.source + "." + k] = a[k]; }); });
    res.monthly.forEach(function (a) { out["month." + a.month + "." + a.source + ".roas_reported"] = a.roas_reported; });
    return out;
  }
  function changed(a, b) {
    var ca = cells(a), cb = cells(b), nch = 0;
    Object.keys(ca).forEach(function (k) {
      var x = ca[k], y = cb[k];
      if (!(x === y || (x !== null && y !== null && Math.abs(x - y) < 1e-9))) nch += 1;
    });
    return nch;
  }

  function canon(D) {
    var out = { validate: validate(D), store: storeGap(D), ladder: [] }, i;
    for (i = 0; i < 5; i++) out.ladder.push(compute(D, { rung: i }));
    out.anti = compute(D, { anti: true });
    var base = compute(D, { rung: 4 });
    out.breaks = {};
    ["cur_app", "ev_date", "no_reattr"].forEach(function (k) {
      var o = { rung: 4 }; o[k] = true;
      var r = compute(D, o);
      out.breaks[k] = { result: r, changed: changed(base, r) };
    });
    var lb = {};
    [1, 3, 7, 14, 30].forEach(function (L) { lb[String(L)] = compute(D, { rung: 3, lookback: L }).head; });
    out.levers = {
      lookback: lb, vt_off: compute(D, { rung: 3, vt: false }).head,
      by_source_lb1: compute(D, { rung: 3, lookback: 1 }).by_source,
      by_source_lb30: compute(D, { rung: 3, lookback: 30 }).by_source,
      by_source_vt_off: compute(D, { rung: 3, vt: false }).by_source
    };
    return out;
  }

  var ENGINE = { RUNGS: RUNGS, compute: compute, validate: validate, storeGap: storeGap, ctitStats: ctitStats, changed: changed, canon: canon };
  if (typeof module !== "undefined" && module.exports) { module.exports = ENGINE; return; }
  root.APPSFLYER_ENGINE = ENGINE;

  /* ------------------------------------------------------------------ widgets ------------------------------------------------------------------ */
  var D = root.APPSFLYER_BENCH_DATA;
  if (!D || typeof document === "undefined") return;

  function gbp(p) { return p === null || p === undefined ? "n/a" : "£" + (p / 100).toLocaleString("en-GB", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); }
  function gbpu(v) { return v === null || v === undefined ? "n/a" : "£" + v.toFixed(2); }
  function pct(v) { return v === null || v === undefined ? "n/a" : v.toFixed(1) + "%"; }
  function num(v) { return v === null || v === undefined ? "n/a" : v.toLocaleString("en-GB"); }
  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html !== undefined) e.innerHTML = html; return e; }
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  var RAIL = "Rows are constructed for Kettle &amp; Co. Column names, default windows and metric formulas follow AppsFlyer's published documentation as read on the date shown; a real account also applies attribution rules, fraud rules and privacy thresholds that are not public.";
  var READ = "Documentation read 2026-12-10. Rows generated " + D.meta.generated + ", seed " + D.meta.seed + ".";

  /* ---------- the full bench (b8) ---------- */
  var benchEl = document.getElementById("af-bench");
  var state = { rung: 4, lookback: 7, vt: true, cur_app: false, ev_date: false, no_reattr: false, anti: false };
  function opts(extra) {
    var o = { rung: state.rung, lookback: state.lookback, vt: state.vt, cur_app: state.cur_app, ev_date: state.ev_date, no_reattr: state.no_reattr, anti: state.anti };
    if (extra) Object.keys(extra).forEach(function (k) { o[k] = extra[k]; });
    return o;
  }
  var API = {
    setRung: function (id) { var i = typeof id === "number" ? id : RUNGS.indexOf(id); if (i < 0) return null; state.rung = i; state.anti = false; return render(); },
    setLever: function (name, value) {
      if (name === "lookback") state.lookback = Math.max(1, Math.min(30, parseInt(value, 10) || 7));
      else if (name === "vt" || name === "view_through") state.vt = !!value && value !== "off";
      else return null;
      return render();
    },
    setBreak: function (name, on) { if (!(name in state) || ["cur_app", "ev_date", "no_reattr"].indexOf(name) < 0) return null; state[name] = !!on; return render(); },
    setAnti: function (on) { state.anti = !!on; return render(); },
    reset: function () { state = { rung: 4, lookback: 7, vt: true, cur_app: false, ev_date: false, no_reattr: false, anti: false }; return render(); },
    state: function () { return JSON.parse(JSON.stringify(state)); },
    compute: function (o) { return compute(D, o); },
    validate: function () { return validate(D); },
    storeGap: function () { return storeGap(D); },
    canon: function () { return canon(D); }
  };
  root.APPSFLYER_BENCH = API;

  function tile(label, value, sub) { return '<div class="af-big"><b>' + value + "</b><span>" + label + (sub ? '<br><i class="af-dim">' + sub + "</i>" : "") + "</span></div>"; }

  function render() {
    var res = compute(D, opts());
    if (!benchEl) return res;
    var raw = compute(D, { rung: 0, lookback: state.lookback, vt: state.vt });
    var clean = compute(D, { rung: 4, lookback: state.lookback, vt: state.vt });
    var h = res.head, V = validate(D), G = storeGap(D), html = "";
    html += '<div class="af-scope">' + RAIL + ' <span class="af-dim">' + READ + "</span></div>";

    /* stage 1 */
    html += '<h3 class="af-h">Stage 1 - Validate: rows found against rows planted</h3>';
    html += '<div class="af-tablewrap"><table class="clean af-cases"><thead><tr><th>Check on the delivered rows</th><th>Found</th><th>Planted</th><th>Verdict</th></tr></thead><tbody>';
    V.checks.forEach(function (c) {
      var okc = c.planted === null ? "see note" : (c.found === c.planted ? "all found" : "MISMATCH");
      html += '<tr data-check="' + c.id + '"><td>' + esc(c.label) + (c.note ? '<span class="af-doc">' + esc(c.note) + "</span>" : "") + "</td><td><b>" + num(c.found) + "</b></td><td>" + (c.planted === null ? "-" : num(c.planted)) + "</td><td>" + okc + "</td></tr>";
    });
    html += "</tbody></table></div>";
    html += '<p class="af-note">' + num(h.install_rows) + " install rows and " + num(D.ev.u.length) + " in-app event rows were delivered. The generator recorded how many of each defect it planted, so a check that finds fewer has a bug.</p>";

    html += '<h3 class="af-h">Click-to-install time by media source <span class="af-tag m">our rule, not Protect360</span></h3>';
    html += '<div class="af-tablewrap"><table class="clean af-cases"><thead><tr><th>Media source</th><th>Installs</th><th>10 s or less</th><th>Over 60 min</th><th>Over 5 h</th><th>Installs per 100 clicks</th><th>Flag</th></tr></thead><tbody>';
    V.ctit.forEach(function (x) {
      html += "<tr" + (x.flag ? ' class="af-fail"' : "") + "><td><code>" + esc(x.source) + "</code></td><td>" + num(x.installs) + "</td><td>" + pct(x.short_share) + "</td><td>" + pct(x.long_share) + "</td><td>" + pct(x.very_long_share) + "</td><td>" + (x.cvr === null ? "no paid clicks" : x.cvr.toFixed(2)) + "</td><td>" + (x.flag || "-") + "</td></tr>";
    });
    html += "</tbody></table></div>";
    html += '<p class="af-note">Flag rule used here: more than 50% of click installs over 60 minutes together with fewer than 0.5 installs per 100 clicks (both are benchmarks AppsFlyer publishes), or 20% or more of click installs at 10 seconds or less (our own threshold; AppsFlyer does not publish its own). Email has long gaps too, yet it is an owned channel with no paid clicks, so it is not flagged.</p>';

    html += '<h3 class="af-h">Store console against AppsFlyer, whole window</h3>';
    html += '<div class="af-tablewrap"><table class="clean af-cases"><tbody>';
    html += "<tr><td>Store downloads (Google Play " + num(G.by_store[0].downloads) + ", App Store " + num(G.by_store[1].downloads) + ")</td><td><b>" + num(G.store_downloads) + "</b></td></tr>";
    html += "<tr><td>minus downloads never opened, or not yet opened when the extract ended<span class=\"af-doc\">the store counts the download, AppsFlyer counts the first launch; planted " + num(G.never_launched_planted) + "</span></td><td>-" + num(G.never_launched) + "</td></tr>";
    html += "<tr><td>minus reinstalls inside the " + D.meta.reattribution_days + "-day re-attribution window<span class=\"af-doc\">a download for the store, not a new install for AppsFlyer</span></td><td>-" + num(G.reinstalls) + "</td></tr>";
    html += "<tr><td>plus installs downloaded before the window, first opened inside it<span class=\"af-doc\">the store dates the download, AppsFlyer dates the first launch</span></td><td>+" + num(G.downloaded_before_window) + "</td></tr>";
    html += "<tr><td>plus Android installs from outside the store<span class=\"af-doc\">Google Play never sees them</span></td><td>+" + num(G.out_of_store) + "</td></tr>";
    html += "<tr><td><b>AppsFlyer installs, one row per install</b></td><td><b>" + num(G.appsflyer_installs) + "</b></td></tr>";
    html += "</tbody></table></div>";
    html += '<p class="af-note">Gap ' + num(G.gap) + " (" + pct(100 * G.gap / G.store_downloads) + " of store downloads). " + pct(G.launch_rate) + " of downloads were opened inside the window.</p>";

    /* stage 2 */
    html += '<h3 class="af-h">Stage 2 - Metrics: the same headline numbers on every rung</h3>';
    html += '<div class="af-row"><label>Click lookback window <input type="range" id="af-lb" min="1" max="30" step="1" value="' + state.lookback + '"> <b id="af-lbv">' + state.lookback + (state.lookback === 1 ? " day" : " days") + '</b></label><label><input type="checkbox" id="af-vt"' + (state.vt ? " checked" : "") + '> View-through attribution on (24 hours)</label> <span class="af-tag m">modelled lever</span></div>';
    html += '<div class="af-tablewrap"><table class="clean af-costs"><thead><tr><th>Rung</th><th>Installs</th><th>Organic share</th><th>Revenue</th><th>eCPI</th><th>ROAS</th><th>ROI</th><th>ARPU</th><th>Day 7 retention</th></tr></thead><tbody>';
    RUNGS.forEach(function (id, i) {
      var r = compute(D, opts({ rung: i, anti: false })).head;
      html += '<tr data-rung="' + id + '"' + (!state.anti && state.rung === i ? ' class="af-on"' : "") + "><td><b>" + (i + 1) + ". " + RUNG_LABEL[id] + '</b><span class="af-doc">' + RUNG_DOC[id] + "</span></td><td>" + num(r.installs) + "</td><td>" + pct(r.organic_share) + "</td><td>" + gbp(r.revenue) + "</td><td>" + gbpu(r.ecpi) + "</td><td>" + pct(r.roas) + "</td><td>" + pct(r.roi) + "</td><td>" + gbpu(r.arpu) + "</td><td>" + pct(r.ret7) + "</td></tr>";
    });
    html += "</tbody></table></div>";
    html += '<p class="af-note">Click a rung to select it. Each rung keeps the fixes of the rungs above it. Cost is ' + gbp(clean.head.cost) + " on every rung: the money was spent whatever the rows say.</p>";

    html += '<div class="af-row"><button type="button" class="btn af-anti' + (state.anti ? " is-on" : "") + '" id="af-anti">Count every install row, skip validation</button>';
    html += '<button type="button" class="btn af-break' + (state.cur_app ? " is-on" : "") + '" data-break="cur_app">Treat missing currency as app currency</button>';
    html += '<button type="button" class="btn af-break' + (state.ev_date ? " is-on" : "") + '" data-break="ev_date">Group revenue by event date and call it LTV</button>';
    html += '<button type="button" class="btn af-break' + (state.no_reattr ? " is-on" : "") + '" data-break="no_reattr">Ignore the re-attribution window</button>';
    html += '<button type="button" class="btn" id="af-reset">Reset</button></div>';

    var notes = [];
    if (state.anti) {
      var best = null;
      res.by_source.forEach(function (a, i2) { var cl = clean.by_source[i2]; if (a.roas !== null && (best === null || a.roas > best.a.roas)) best = { a: a, c: cl }; });
      notes.push("Anti-lever on: every delivered row is counted and the campaign with no cost is treated as free. <code>" + esc(best.a.source) + "</code> now shows ROAS " + pct(best.a.roas) + "; validated, the same source shows " + (best.c.flagged ? "no installs of its own (flagged)" : pct(best.c.roas)) + ". Total ROAS reads " + pct(h.roas) + " against a validated " + pct(clean.head.roas) + ".");
    }
    [["cur_app", "Missing currency read as GBP"], ["ev_date", "Revenue grouped by event date"], ["no_reattr", "Re-attribution window ignored"]].forEach(function (b) {
      if (!state[b[0]] || state.anti) return;
      var o2 = opts(); o2[b[0]] = false;
      var without = compute(D, o2);
      var o3 = opts({ cur_app: false, ev_date: false, no_reattr: false }); o3[b[0]] = true;
      var alone = compute(D, o3), baseAlone = compute(D, opts({ cur_app: false, ev_date: false, no_reattr: false }));
      var nch = changed(baseAlone, alone), extra = "";
      if (b[0] === "cur_app") extra = "revenue " + gbp(baseAlone.head.revenue) + " becomes " + gbp(alone.head.revenue) + ", ROAS " + pct(baseAlone.head.roas) + " becomes " + pct(alone.head.roas);
      if (b[0] === "ev_date") { var m1 = baseAlone.monthly[baseAlone.monthly.length - 1], m2 = alone.monthly[alone.monthly.length - 1]; extra = "September ROAS for all paid sources " + pct(m1.roas_reported) + " becomes " + pct(m2.roas_reported); }
      if (b[0] === "no_reattr") extra = "installs " + num(baseAlone.head.installs) + " become " + num(alone.head.installs) + ", eCPI " + gbpu(baseAlone.head.ecpi) + " becomes " + gbpu(alone.head.ecpi) + ", ARPU " + gbpu(baseAlone.head.arpu) + " becomes " + gbpu(alone.head.arpu);
      notes.push(b[1] + ": " + nch + " results change on this rung (" + extra + ").");
      void without;
    });
    if (notes.length) html += '<div class="af-stamp" id="af-notes">' + notes.join("<br>") + "</div>";

    html += '<div class="af-two" id="af-head">';
    html += tile("ROAS as delivered", pct(raw.head.roas), "rung 1, no checks") + tile("ROAS, selected state", pct(h.roas), state.anti ? "anti-lever" : RUNG_LABEL[res.rung]);
    html += tile("eCPI", gbpu(h.ecpi), "cost / attributions") + tile("ROI", pct(h.roi), "(revenue - cost) / cost") + tile("ARPU", gbpu(h.arpu), "revenue / unique users") + tile("Organic share", pct(h.organic_share), num(h.non_organic) + " non-organic of " + num(h.installs));
    html += tile("Retention", pct(h.ret1) + " / " + pct(h.ret7) + " / " + pct(h.ret30), "day 1 / day 7 / day 30");
    html += "</div>";

    html += '<h3 class="af-h">By media source, ' + (state.anti ? "anti-lever" : "rung " + (state.rung + 1) + ": " + RUNG_LABEL[res.rung].toLowerCase()) + "</h3>";
    html += '<div class="af-tablewrap"><table class="clean af-cases" id="af-src"><thead><tr><th>Media source</th><th>Installs</th><th>Cost</th><th>Revenue</th><th>eCPI</th><th>ROAS</th><th>ROI</th><th>ARPU</th><th>Day 7</th></tr></thead><tbody>';
    res.by_source.forEach(function (a) {
      html += "<tr" + (a.flagged ? ' class="af-fail"' : "") + "><td><code>" + esc(a.source) + "</code>" + (a.flagged ? ' <span class="af-tag m">flagged</span>' : "") + (a.partial_cost ? '<span class="af-doc">one campaign has no cost: left out of eCPI, ROAS and ROI</span>' : "") + "</td><td>" + num(a.installs) + "</td><td>" + (a.cost === null ? "-" : gbp(a.cost)) + "</td><td>" + gbp(a.revenue) + "</td><td>" + gbpu(a.ecpi) + "</td><td>" + pct(a.roas) + "</td><td>" + pct(a.roi) + "</td><td>" + gbpu(a.arpu) + "</td><td>" + pct(a.ret7) + "</td></tr>";
    });
    html += "</tbody></table></div>";
    html += '<details class="af-pol"><summary>By campaign</summary><div class="af-tablewrap"><table class="clean af-cases" id="af-camp"><thead><tr><th>Campaign</th><th>Media source</th><th>Installs</th><th>Cost</th><th>Revenue</th><th>eCPI</th><th>ROAS</th></tr></thead><tbody>';
    res.by_campaign.forEach(function (a) {
      html += "<tr><td><code>" + esc(a.campaign) + "</code></td><td>" + esc(a.source) + "</td><td>" + num(a.installs) + "</td><td>" + (a.cost_missing && !state.anti ? "no cost on file" : (a.cost === null ? "owned, no media cost" : gbp(a.cost))) + "</td><td>" + gbp(a.revenue) + "</td><td>" + gbpu(a.ecpi) + "</td><td>" + pct(a.roas) + "</td></tr>";
    });
    html += "</tbody></table></div></details>";

    html += '<h3 class="af-h">LTV view against activity view, paid sources with cost</h3>';
    html += '<div class="af-tablewrap"><table class="clean af-cases" id="af-month"><thead><tr><th>Month</th><th>Media source</th><th>Cost</th><th>LTV revenue<span class="af-doc">grouped by install date</span></th><th>Activity revenue<span class="af-doc">grouped by event date</span></th><th>ROAS reported as LTV</th></tr></thead><tbody>';
    res.monthly.forEach(function (a) {
      html += "<tr" + (a.source === "all paid" ? ' class="af-on"' : "") + "><td>" + a.month + "</td><td>" + esc(a.source) + "</td><td>" + gbp(a.cost) + "</td><td>" + gbp(a.ltv_revenue) + "</td><td>" + gbp(a.activity_revenue) + "</td><td><b>" + pct(a.roas_reported) + "</b>" + (state.ev_date ? ' <span class="af-tag m">activity</span>' : "") + "</td></tr>";
    });
    html += "</tbody></table></div>";
    html += '<p class="af-note">LTV revenue counts everything a month\'s installers spent up to the end of the extract, so the newest cohort has had the least time. Activity revenue counts what was spent inside the month by anyone. They answer different questions and must not share a column.</p>';
    benchEl.innerHTML = html;

    benchEl.querySelectorAll("tr[data-rung]").forEach(function (tr) { tr.addEventListener("click", function () { API.setRung(tr.getAttribute("data-rung")); }); });
    var lb = document.getElementById("af-lb");
    lb.addEventListener("change", function () { API.setLever("lookback", lb.value); });
    lb.addEventListener("input", function () { document.getElementById("af-lbv").textContent = lb.value + (lb.value === "1" ? " day" : " days"); });
    document.getElementById("af-vt").addEventListener("change", function (e) { API.setLever("vt", e.target.checked); });
    document.getElementById("af-anti").addEventListener("click", function () { API.setAnti(!state.anti); });
    document.getElementById("af-reset").addEventListener("click", function () { API.reset(); });
    benchEl.querySelectorAll("button[data-break]").forEach(function (b) { b.addEventListener("click", function () { var k = b.getAttribute("data-break"); API.setBreak(k, !state[k]); }); });
    return res;
  }

  /* ---------- mini window lever (a2) ---------- */
  var winEl = document.getElementById("af-window-mini");
  var win = { lookback: 7, vt: true };
  function renderWin() {
    var base = compute(D, { rung: 3 }), res = compute(D, { rung: 3, lookback: win.lookback, vt: win.vt });
    if (!winEl) return res;
    var html = '<div class="af-scope">' + RAIL + ' <span class="af-dim">' + READ + "</span></div>";
    html += '<div class="af-row"><label>Click lookback window <input type="range" id="af-wlb" min="1" max="30" step="1" value="' + win.lookback + '"> <b id="af-wlbv">' + win.lookback + (win.lookback === 1 ? " day" : " days") + '</b></label><label><input type="checkbox" id="af-wvt"' + (win.vt ? " checked" : "") + '> View-through attribution on (24 hours)</label> <span class="af-tag m">modelled lever</span></div>';
    html += '<div class="af-two">' + tile("Organic share", pct(res.head.organic_share), "at the default 7 days: " + pct(base.head.organic_share)) + tile("Non-organic installs", num(res.head.non_organic), "of " + num(res.head.installs) + " installs") + tile("eCPI", gbpu(res.head.ecpi), "at the default: " + gbpu(base.head.ecpi)) + "</div>";
    html += '<div class="af-tablewrap"><table class="clean af-cases" id="af-wtab"><thead><tr><th>Media source</th><th>Installs at 7 days, view-through on</th><th>Installs at this setting</th><th>Change</th></tr></thead><tbody>';
    res.by_source.forEach(function (a, i) {
      var d = a.installs - base.by_source[i].installs;
      html += "<tr><td><code>" + esc(a.source) + "</code></td><td>" + num(base.by_source[i].installs) + "</td><td><b>" + num(a.installs) + "</b></td><td>" + (d > 0 ? "+" : "") + d + "</td></tr>";
    });
    html += "</tbody></table></div>";
    html += '<p class="af-note">The same ' + num(res.head.installs) + ' installs every time: only the credit moves. The rule here is the simple one (last click inside the window, else the last impression inside 24 hours, else organic). A real account sets windows per media source and applies more rules than these.</p>';
    winEl.innerHTML = html;
    var lb = document.getElementById("af-wlb");
    lb.addEventListener("change", function () { win.lookback = parseInt(lb.value, 10); renderWin(); });
    lb.addEventListener("input", function () { document.getElementById("af-wlbv").textContent = lb.value + (lb.value === "1" ? " day" : " days"); });
    document.getElementById("af-wvt").addEventListener("change", function (e) { win.vt = e.target.checked; renderWin(); });
    return res;
  }
  root.APPSFLYER_WINDOW = { set: function (lookback, vt) { win.lookback = Math.max(1, Math.min(30, parseInt(lookback, 10) || 7)); if (vt !== undefined) win.vt = !!vt; return renderWin(); }, state: function () { return { lookback: win.lookback, vt: win.vt }; } };

  /* ---------- mini discrepancy splitter (a5) ---------- */
  var gapEl = document.getElementById("af-gap-mini");
  var gapOn = { never: false, rein: false, before: false, oos: false };
  function renderGap() {
    var G = storeGap(D);
    if (!gapEl) return G;
    var parts = [
      ["never", "Downloads never opened, or not yet opened when the extract ended", -G.never_launched, "The store counts the download. AppsFlyer counts the first launch."],
      ["rein", "Reinstalls inside the " + D.meta.reattribution_days + "-day re-attribution window", -G.reinstalls, "A download for the store. Not a new install for AppsFlyer."],
      ["before", "Downloaded before the window, first opened inside it", G.downloaded_before_window, "The store dates the download. AppsFlyer dates the first launch."],
      ["oos", "Android installs from outside the store", G.out_of_store, "Google Play never sees them. AppsFlyer counts them."]
    ];
    var explained = G.store_downloads;
    parts.forEach(function (p) { if (gapOn[p[0]]) explained += p[2]; });
    var left = explained - G.appsflyer_installs;
    var html = '<div class="af-scope">' + RAIL + ' <span class="af-dim">' + READ + "</span></div>";
    html += '<div class="af-two">' + tile("Store downloads", num(G.store_downloads), "Google Play " + num(G.by_store[0].downloads) + ", App Store " + num(G.by_store[1].downloads)) + tile("AppsFlyer installs", num(G.appsflyer_installs), "one row per install") + tile("Gap still unexplained", num(left), "of a starting gap of " + num(G.gap)) + "</div>";
    html += '<div class="af-tablewrap"><table class="clean af-cases" id="af-gtab"><thead><tr><th>Documented cause</th><th>Rows</th><th>Apply</th></tr></thead><tbody>';
    parts.forEach(function (p) {
      html += "<tr><td>" + p[1] + '<span class="af-doc">' + p[3] + "</span></td><td>" + (p[2] > 0 ? "+" : "") + num(p[2]) + '</td><td><label><input type="checkbox" data-gap="' + p[0] + '"' + (gapOn[p[0]] ? " checked" : "") + "> apply</label></td></tr>";
    });
    html += "</tbody></table></div>";
    html += '<p class="af-note">Tick the causes one by one. With all four applied the gap is ' + (G.store_downloads - G.never_launched - G.reinstalls + G.downloaded_before_window + G.out_of_store - G.appsflyer_installs) + ". " + pct(G.launch_rate) + " of the store's downloads were opened inside the window. In a real account the first line cannot be counted directly: it is what remains after the other causes.</p>";
    gapEl.innerHTML = html;
    gapEl.querySelectorAll("input[data-gap]").forEach(function (cb) { cb.addEventListener("change", function () { gapOn[cb.getAttribute("data-gap")] = cb.checked; renderGap(); }); });
    return G;
  }
  root.APPSFLYER_GAP = { set: function (name, on) { if (name in gapOn) gapOn[name] = !!on; return renderGap(); }, all: function (on) { Object.keys(gapOn).forEach(function (k) { gapOn[k] = !!on; }); return renderGap(); } };

  function boot() { if (benchEl) render(); if (winEl) renderWin(); if (gapEl) renderGap(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})(typeof window !== "undefined" ? window : this);
