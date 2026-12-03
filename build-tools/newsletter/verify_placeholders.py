#!/usr/bin/env python3
"""Fail if any [[ ... ]] drafting placeholder (or stray [[ / ]]) remains in a newsletter
HTML file, or if any link has an empty or '#' destination.
Usage: python3 verify_placeholders.py issue.html"""
import re, sys
t = open(sys.argv[1], encoding="utf-8").read()
# ignore HTML comments (the drafting-workflow comment mentions the [[ ]] pattern)
t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
hits = [re.sub(r"\s+", " ", h) for h in re.findall(r"\[\[.*?\]\]", t, flags=re.S)]
stray = re.findall(r"\[\[|\]\]", re.sub(r"\[\[.*?\]\]", "", t, flags=re.S))
bad_hrefs = []
for m in re.finditer(r"""href\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>"']+))""", t, flags=re.I):
    v = next((g for g in m.groups() if g is not None), "").strip()
    if v in ("", "#"):
        bad_hrefs.append(v or "(empty)")
if hits or stray or bad_hrefs:
    print(f"FAIL: {len(hits)} unresolved placeholder(s), {len(stray)} stray bracket marker(s), {len(bad_hrefs)} empty/# link(s)")
    for h in hits: print("  ", h)
    sys.exit(1)
print("PASS: no unresolved placeholders found")
