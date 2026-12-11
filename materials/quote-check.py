"""Check that every double-quoted phrase of 6+ words on a page appears verbatim in the saved AppsFlyer sources.
Usage: python3 materials/quote-check.py courses/a1-...html [more pages]. Prints MISS lines; exit 1 if any.
Quotes that are the page's own words (dialogue, sample messages) show as MISS and must be judged by eye."""
import glob, html, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
def norm(s):
    for a, b in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'), ("—", "-"), ("–", "-"), (" ", " ")):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).lower()
src = norm(" ".join(open(f, errors="replace").read() for f in glob.glob(os.path.join(H, "sources", "*.txt"))))
src_loose = re.sub(r"\s*-\s*", "-", src)
bad = 0
for p in sys.argv[1:]:
    t = open(p).read()
    t = re.sub(r"<svg.*?</svg>|<script.*?</script>|<head>.*?</head>", " ", t, flags=re.S)
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    qs = [q for q in re.findall(r'"([^"\n]{20,400})"', t) if len(q.split()) >= 6]
    miss = [q for q in qs if norm(q).rstrip(".,") not in src and re.sub(r"\s*-\s*", "-", norm(q).rstrip(".,")) not in src_loose]
    print("%s: %d quotes, %d not found at source" % (os.path.basename(p), len(qs), len(miss)))
    for q in miss: print("  MISS: " + q)
    bad += len(miss)
sys.exit(1 if bad else 0)
