# Contributing to FreeTier Atlas

## What we accept

- A provider you have **actually tried**, with facts you can source.
- Corrections to existing entries, with a source.

## What we do not accept

- Rumors, marketing copy, or claims without a link.
- Instructions for evading a provider's terms or enforcement.
- Paid placements or affiliate links.

## How to add or update a provider

1. Copy an existing file in `data/providers/` and name it after the provider
   (lowercase, e.g. `hoody.yaml`).
2. Fill in every field you can verify. Leave a field out — or write
   "not recorded" — rather than guessing.
3. Every entry needs at least one `source` (a link to the provider's site,
   docs, or terms page) and a `last_verified` date.
4. Run `python3 scripts/build.py` to regenerate the site, and check
   `docs/index.html` in a browser.
5. Open a pull request describing what you tried and what you verified.

## Data rules

- Write what you verified, not what you assume.
- Quote terms briefly and link the source; do not paste whole terms pages.
- If a provider enforced against a use, record the enforcement with its date.
  The action is what counts, even when the terms text says something else.
- Keep entries small and dated. Fresh, narrow facts beat stale, broad ones.
