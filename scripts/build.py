#!/usr/bin/env python3
"""Build docs/index.html from data/providers/*.yaml.

Run from the repository root:  python3 scripts/build.py
No dependencies beyond PyYAML. Output is a static page with no backend.
GitHub Pages publishes this repository from the main branch /docs folder.
"""
import html
import os
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data", "providers")
OUT = os.path.join(ROOT, "docs", "index.html")

STATUS_ORDER = {
    "active": 0,
    "active (capacity-limited)": 1,
    "active (unstable)": 2,
    "closed (enforced)": 3,
}


def esc(value):
    return html.escape(str(value), quote=True)


def load_providers():
    providers = []
    for fname in sorted(os.listdir(DATA_DIR)):
        if not fname.endswith(".yaml"):
            continue
        with open(os.path.join(DATA_DIR, fname), encoding="utf-8") as f:
            p = yaml.safe_load(f)
        p["_file"] = fname
        providers.append(p)
    providers.sort(key=lambda p: (STATUS_ORDER.get(p.get("status", ""), 9), p["name"].lower()))
    return providers


def card(p):
    regions = ", ".join(p.get("regions") or [])
    sources = " · ".join(
        f'<a href="{esc(s)}">{esc(s)}</a>' if s.startswith("http") else esc(s)
        for s in (p.get("source") or [])
    )
    search_text = " ".join([
        p["name"], p.get("type", ""), p.get("cost", ""), regions,
        p.get("status", ""), p.get("terms_notes", ""),
    ]).lower()
    return f"""  <article class="card" data-text="{esc(search_text)}">
    <h2><a href="{esc(p['url'])}">{esc(p['name'])}</a></h2>
    <p class="meta"><span class="label">Status:</span> {esc(p.get('status', ''))}</p>
    <p class="meta"><span class="label">Verification:</span> {esc(p.get('verification', ''))}</p>
    <p class="meta"><span class="label">Type:</span> {esc(p.get('type', ''))} · <span class="label">Cost:</span> {esc(p.get('cost', ''))}</p>
    <p class="meta"><span class="label">Resources:</span> {esc(p.get('resources', ''))}</p>
    <p class="meta"><span class="label">Regions:</span> {esc(regions)}</p>
    <p class="meta"><span class="label">Signup:</span> {esc(p.get('signup', ''))}</p>
    <p class="meta"><span class="label">Expiry:</span> {esc(p.get('expiry', ''))}</p>
    <p class="terms"><span class="label">Terms note:</span> {esc(p.get('terms_notes', ''))}</p>
    <p class="meta">Source: {sources} · Last verified: {esc(p.get('last_verified', ''))}</p>
  </article>
"""


def build():
    providers = load_providers()
    cards = "\n".join(card(p) for p in providers)
    today = datetime.now(ZoneInfo("Asia/Shanghai")).date().isoformat()
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>FreeTier Atlas — an open directory of free-tier hosting</title>
<meta name="description" content="An open, sourced directory of free-tier cloud hosting offers. Verified facts, not marketing claims. No ads, no tracking.">
<meta name="theme-color" content="#ffffff">
<style>
  html {{ -webkit-text-size-adjust: 100%; }}
  body {{ font-family: system-ui, -apple-system, sans-serif; max-width: 860px; margin: 0 auto; padding: 24px 16px; color: #1a1a1a; line-height: 1.55; overflow-wrap: break-word; }}
  .card h2 a, .meta a {{ overflow-wrap: anywhere; word-break: break-word; }}
  .terms {{ overflow-wrap: break-word; }}
  @media (max-width: 560px) {{
    body {{ padding: 16px 12px; }}
    h1 {{ font-size: 24px; }}
    .card {{ padding: 14px; }}
    .card h2 {{ font-size: 18px; }}
    input[type="search"] {{ font-size: 16px; }}
  }}
  body {{ font-family: system-ui, -apple-system, sans-serif; max-width: 860px; margin: 0 auto; padding: 24px 16px; color: #1a1a1a; line-height: 1.55; }}
  header {{ border-bottom: 1px solid #ddd; padding-bottom: 16px; margin-bottom: 24px; }}
  h1 {{ margin: 0 0 4px; font-size: 28px; }}
  .tagline {{ color: #555; margin: 0; }}
  .status {{ display: inline-block; background: #fff3cd; border: 1px solid #e6c87a; border-radius: 4px; padding: 2px 8px; font-size: 13px; margin-top: 12px; }}
  input[type="search"] {{ width: 100%; padding: 10px 12px; font-size: 16px; border: 1px solid #bbb; border-radius: 6px; margin: 8px 0 20px; box-sizing: border-box; }}
  .card {{ border: 1px solid #ddd; border-radius: 8px; padding: 16px; margin-bottom: 16px; }}
  .card h2 {{ margin: 0 0 4px; font-size: 20px; }}
  .card h2 a {{ color: #0b5fff; text-decoration: none; }}
  .meta {{ color: #555; font-size: 14px; margin: 4px 0; }}
  .label {{ font-weight: 600; }}
  .terms {{ background: #f6f6f6; border-left: 3px solid #999; padding: 8px 12px; font-size: 14px; margin: 10px 0 0; }}
  section {{ margin-top: 32px; }}
  footer {{ border-top: 1px solid #ddd; margin-top: 40px; padding-top: 12px; color: #777; font-size: 13px; }}
</style>
</head>
<body>
<header>
  <h1>FreeTier Atlas</h1>
  <p class="tagline">An open, sourced directory of free-tier cloud hosting — verified facts, not marketing claims. No ads, no tracking, no affiliate links.</p>
  <span class="status">Status: early development — {len(providers)} providers listed so far. Corrections welcome.</span>
</header>

<input type="search" id="q" placeholder="Search providers, regions, e.g. card, Tokyo…" oninput="filterCards()">

<main id="list">
{cards}</main>

<section>
  <h2>How we verify</h2>
  <p>Every fact on this page carries a source and a “last verified” date. We only list what someone actually tried and can link to. If a fact is wrong, open an issue or a pull request — corrections are the whole point.</p>
</section>

<section>
  <h2>Contribute</h2>
  <p>Add a provider you have actually tried, with sources, in <code>data/providers/*.yaml</code>. Keep claims small and dated: write what you verified, not what you assume. See <a href="https://github.com/comelo625/freetier-atlas/blob/main/docs/CONTRIBUTING.md">CONTRIBUTING.md</a>.</p>
</section>

<footer>
  FreeTier Atlas — code MIT, data CC BY 4.0. Last updated: {today}.<br>
  Infrastructure partner: (none yet — this space is reserved for a future sponsor, by agreement.)
</footer>

<script data-goatcounter="https://freetieratlas.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
<script>
function filterCards() {{
  const q = document.getElementById('q').value.toLowerCase();
  document.querySelectorAll('#list .card').forEach(c => {{
    c.style.display = c.dataset.text.includes(q) ? '' : 'none';
  }});
}}
</script>
</body>
</html>
"""
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"Built {OUT} with {len(providers)} providers.")


if __name__ == "__main__":
    sys.exit(build())
