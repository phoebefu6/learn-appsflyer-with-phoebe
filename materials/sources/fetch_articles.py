"""Fetch AppsFlyer Help Center articles through the public Help Center API and save plain text.
Read-only. Usage: python3 fetch_articles.py <id> [<id> ...]. Writes hc-<id>.txt (title, updated_at, body text)."""
import sys, json, re, html, urllib.request, time
def text(h):
    h = re.sub(r"(?is)<(script|style).*?</\1>", "", h)
    h = re.sub(r"(?i)<br\s*/?>|</p>|</li>|</tr>|</h[1-6]>|</div>", "\n", h)
    h = re.sub(r"(?i)</t[dh]>", " | ", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = html.unescape(h).replace("\xa0", " ")
    return re.sub(r"\n\s*\n+", "\n", re.sub(r"[ \t]+", " ", h)).strip()
for i in sys.argv[1:]:
    u = "https://support.appsflyer.com/api/v2/help_center/en-us/articles/%s.json" % i
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (research reader)"})
        a = json.load(urllib.request.urlopen(req, timeout=40))["article"]
        open("hc-%s.txt" % i, "w").write("TITLE: %s\nURL: https://support.appsflyer.com/hc/en-us/articles/%s\nUPDATED: %s\nEDITED: %s\nREAD: 2026-12-10\n\n%s\n" % (a["title"], i, a.get("updated_at"), a.get("edited_at"), text(a["body"] or "")))
        print(i, "OK", len(a["body"] or ""), a["title"])
    except Exception as e:
        print(i, "FAIL", e)
    time.sleep(0.4)
