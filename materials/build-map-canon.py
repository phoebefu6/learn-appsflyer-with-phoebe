"""Regenerate section 4 of official-course-map.md from the live engine (run after any data or engine change):
python3 materials/print-canon.py > materials/bench-canon.md && python3 materials/build-map-canon.py"""
import os
H = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(H, "official-course-map.md"); s = open(p).read()
i = s.index("### 4.1 Rows delivered"); j = s.index("\n## 5. Per-session coverage")
open(p, "w").write(s[:i] + open(os.path.join(H, "bench-canon.md")).read() + s[j:])
print("section 4 rewritten")
