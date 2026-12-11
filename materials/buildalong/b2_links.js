// Builder session 2: parse and audit Kettle & Co's campaign links. The same code runs in a browser console
// (the URL API is identical). Links are CONSTRUCTED; rules quoted in comments come from AppsFlyer's docs.
const links = [
  ["email reorder reminder", "https://kettleandco.onelink.me/Tc7b?pid=Email&c=reorder_reminder&deep_link_value=reorder&deep_link_sub1=last_basket&af_click_lookback=7d"],
  ["QR on the tin insert", "https://kettleandco.onelink.me/Tc7b?pid=teabox_qr&c=tin_insert_qr&deep_link_value=tin_story&af_web_dp=https%3A%2F%2Fkettleandco.example%2Ftins"],
  ["steepmedia autumn blend", "https://app.appsflyer.com/co.kettleandco.teaclub?pid=steepmedia_int&c=uk_autumn_blend_cpi&af_click_lookback=7d&af_viewthrough_lookback=24h"],
  ["brewreach launch", "https://app.appsflyer.com/co.kettleandco.teaclub?pid=brewreach_int&c=jp_launch_cpi&af_click_lookback=45d"],
  ["newsletter footer", "https://kettleandco.onelink.me/Tc7b?c=newsletter_footer&deep_link_value=home"],
  ["instagram bio", "https://kettleandco.onelink.me/Tc7b?pid=Facebook%20Ads&c=bio_link&deep_link_value=home"],
  ["winback email", "https://kettleandco.onelink.me/Tc7b?pid=Email&c=winback_30&is_retargetting=true&deep_link_value=reorder"],
  ["sms reorder", "https://kettleandco.onelink.me/Tc7b?pid=sms&deep_link_value=reorder&af_viewthrough_lookback=3d"],
];
const RESERVED = ["Facebook Ads", "Apple Search Ads", "googleadwords_int"];   // examples; AppsFlyer blocks reserved SRN names as pid on owned media
function audit(name, link) {
  const u = new URL(link), q = u.searchParams, out = [];
  const owned = u.hostname.endsWith(".onelink.me");
  if (!q.get("pid")) out.push("no pid: the media source is the pid value, so this click has no source");
  if (!q.get("c")) out.push("no c: no campaign name");
  if (owned && RESERVED.includes(q.get("pid"))) out.push("pid is a reserved self-reporting network name on an owned link: blocked");
  const lb = q.get("af_click_lookback");
  if (lb) { const m = /^(\d+)([dh])$/.exec(lb); const ok = m && ((m[2] === "d" && +m[1] >= 1 && +m[1] <= 30) || (m[2] === "h" && +m[1] >= 1 && +m[1] <= 23));
    if (!ok) out.push("af_click_lookback=" + lb + " is outside the documented 1-30 days or 1-23 hours"); }
  const vt = q.get("af_viewthrough_lookback");
  if (vt) { const m = /^(\d+)([dh])$/.exec(vt); const ok = m && ((m[2] === "h" && +m[1] >= 1 && +m[1] <= 24) || (m[2] === "d" && +m[1] === 1));
    if (!ok) out.push("af_viewthrough_lookback=" + vt + " is outside the documented 1-24 hours"); }
  for (const k of q.keys()) if (/retarget/i.test(k) && k !== "is_retargeting") out.push("unknown parameter " + k + ": did you mean is_retargeting?");
  if (link.length > 2000) out.push("longer than the documented 2000 characters");
  return { name, host: u.hostname, template: owned ? u.pathname.slice(1) : "(single-platform link for " + u.pathname.slice(1) + ")", pid: q.get("pid"), c: q.get("c"),
           deep_link_value: q.get("deep_link_value"), findings: out };
}
console.log("# b2 - parse and audit Kettle & Co's campaign links (constructed); node " + process.version + ", the URL API a browser console has");
let bad = 0;
for (const [name, link] of links) {
  const r = audit(name, link);
  console.log("\n" + r.name + "\n  " + link + "\n  host " + r.host + " | template " + r.template + " | pid " + r.pid + " | c " + r.c + " | deep_link_value " + r.deep_link_value);
  if (r.findings.length) { bad += 1; r.findings.forEach(f => console.log("  FINDING: " + f)); } else console.log("  ok");
}
console.log("\n" + links.length + " links, " + bad + " with findings, " + (links.length - bad) + " clean");
