#!/usr/bin/env python3
"""Render the leaderboard as a single static HTML file.

Reads only committed JSON in results/. There is no template data and no
placeholder row: if nothing has been scored, the page says so. A leaderboard
showing invented entries would undermine the one thing the benchmark sells.

    python -m bench.score.build_site
"""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path

RESULTS = Path("results")
OUT = Path("site/index.html")

CSS = """
:root{--bg:#f4f0e9;--raised:#fbf8f3;--rule:#d8d0c2;--ink:#1b1815;
--muted:#57504a;--faint:#8a8177;--accent:#2a4fc4;--warn:#886110}
@media(prefers-color-scheme:dark){:root{--bg:#16140f;--raised:#1e1b15;
--rule:#302c24;--ink:#ede8de;--muted:#a79e92;--faint:#6e675d;
--accent:#7e9bff;--warn:#ac7f2c}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);line-height:1.65;
font-family:ui-sans-serif,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
main{max-width:62rem;margin:0 auto;padding:4rem 1.5rem 6rem}
h1{font-size:1.9rem;letter-spacing:-.02em;margin:0}
h2{font-size:1.1rem;margin:3rem 0 .75rem}
p{color:var(--muted);max-width:62ch}
code,td.num,th.num{font-family:ui-monospace,SFMono-Regular,monospace;
font-variant-numeric:tabular-nums}
.sub{font-family:ui-monospace,monospace;font-size:.7rem;letter-spacing:.16em;
text-transform:uppercase;color:var(--faint);margin:.6rem 0 0}
table{width:100%;border-collapse:collapse;margin-top:1rem;font-size:.9rem}
th,td{text-align:left;padding:.6rem .75rem;border-bottom:1px solid var(--rule)}
th{font-family:ui-monospace,monospace;font-size:.66rem;letter-spacing:.12em;
text-transform:uppercase;color:var(--faint);font-weight:600}
td.num,th.num{text-align:right}
.box{border:1px solid var(--rule);background:var(--raised);padding:1.5rem;
margin-top:1.5rem}
.warn{color:var(--warn)}
a{color:var(--accent)}
.rule{border-top:1px solid var(--rule);margin:3rem 0 0}
"""


def load() -> list[dict]:
    rows = []
    for p in sorted(RESULTS.glob("*.json")):
        if p.name.startswith("demo-"):
            continue
        d = json.loads(p.read_text())
        o = d.get("overall", {})
        t1 = d.get("tier_1", {})
        rows.append({
            "name": p.stem,
            "precision": o.get("precision"),
            "coverage": o.get("coverage"),
            "accuracy": o.get("accuracy"),
            "t1_precision": t1.get("precision"),
            "version": d.get("scoring_version", "?"),
            "n": o.get("correct", 0) + o.get("wrong", 0) + o.get("abstained", 0),
        })
    # Rank by precision, then coverage. Never by accuracy — see the note below.
    return sorted(rows, key=lambda r: (-(r["precision"] or 0), -(r["coverage"] or 0)))


def main() -> int:
    rows = load()
    OUT.parent.mkdir(exist_ok=True)

    if rows:
        body = "<table><thead><tr><th>system</th>"
        body += "".join(f'<th class="num">{h}</th>' for h in
                        ("precision", "coverage", "accuracy", "tier-1 precision", "fields"))
        body += "<th>rules</th></tr></thead><tbody>"
        for r in rows:
            body += (
                f"<tr><td>{r['name']}</td>"
                f"<td class=num>{r['precision']}</td>"
                f"<td class=num>{r['coverage']}</td>"
                f"<td class=num>{r['accuracy']}</td>"
                f"<td class=num>{r['t1_precision']}</td>"
                f"<td class=num>{r['n']:,}</td>"
                f"<td><code>v{r['version']}</code></td></tr>"
            )
        body += "</tbody></table>"
    else:
        body = (
            '<div class="box"><p class="sub">No submissions yet</p>'
            "<p>Nothing has been scored. This page lists only results produced by "
            "<code>bench/score/score.py</code> from committed JSON — there are no "
            "example rows, because a leaderboard with invented entries would "
            "undermine the only thing this benchmark is for.</p></div>"
        )

    html = f"""<!doctype html>
<html lang=en><head><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1">
<title>ocr-benchmark-id — Indonesian document OCR leaderboard</title>
<meta name=description content="Public benchmark for OCR on Indonesian identity documents. Ranked on precision and coverage, never accuracy alone.">
<style>{CSS}</style></head><body><main>

<h1>ocr-benchmark-id</h1>
<p class=sub>Indonesian document OCR &middot; KTP &middot; generated {date.today().isoformat()}</p>

<p>There is no shared test set for OCR on Indonesian identity documents, no shared
definition of a correct field, and no way to check any vendor's published accuracy
claim. This is an attempt at one.</p>

<h2>Leaderboard</h2>
<p>Ranked by <strong>precision</strong>, then coverage. Deliberately never by accuracy
&mdash; see below.</p>
{body}

<h2>Abstention is not an error</h2>
<p>A system that says <em>&ldquo;I could not read this&rdquo;</em> behaved correctly.
A system that invents a plausible NIK behaved dangerously. On identity verification a
confident wrong answer costs far more than a refusal: the refusal routes to a human,
the wrong answer does not.</p>

<div class=box>
<p class=sub>Why accuracy is not the ranking metric</p>
<table><thead><tr><th>system</th><th class=num>precision</th>
<th class=num>coverage</th><th class=num>accuracy</th></tr></thead><tbody>
<tr><td>always answers</td><td class=num>0.699</td><td class=num>1.000</td>
<td class=num><strong>0.699</strong></td></tr>
<tr><td>abstains when unsure</td><td class=num><strong>0.953</strong></td>
<td class=num>0.609</td><td class=num>0.581</td></tr>
</tbody></table>
<p>Ranked on accuracy the guesser wins. It is also the system you would never put
near a real onboarding flow. Both numbers must be quoted together: abstain on
everything and precision reaches 1.00 at coverage 0.00.</p>
</div>

<h2>Conflict of interest</h2>
<p>The author builds Indonesian document OCR commercially
(<a href="https://github.com/farroshsy/computervision-api-system">computervision-api-system</a>).
A benchmark whose author competes on it is suspect by default. The safeguards:
the scoring rules were published <strong>before any result existed</strong>, versioned
and dated in git history; the author's own system is scored by the same rules with no
special treatment; submissions are open; and every rule change bumps the version and
re-scores everything. Judge those safeguards rather than taking the claim on trust.</p>

<h2>What this does not measure</h2>
<p class=warn>The public corpus is synthetic. Synthetic performance is a proxy for real
performance and the size of the gap is an open question. Speed, cost, memory, and
robustness to forged documents are all out of scope, and v1 covers KTP only.</p>

<div class=rule></div>
<p class=sub><a href="https://github.com/farroshsy/ocr-benchmark-id">Source, scoring rules and corpus</a></p>

</main></body></html>
"""
    OUT.write_text(html)
    print(f"{OUT}  ({len(rows)} scored system(s))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
