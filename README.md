# FreeTier Atlas

An open, sourced directory of free-tier cloud hosting offers — so developers and students can find honest free hosting for non-commercial projects, with verified facts instead of marketing claims.

**Status: early development — not yet launched. No users yet.**
Do not apply for any hosting grant with this project until it is live with real users.

## What it is

Every free-tier offer lists the same facts, each with a source and a "last verified" date:

- provider, plan name, and link
- resources (CPU / RAM / disk / bandwidth)
- regions
- whether a card, phone, or KYC is required
- expiry / renewal rules
- what the terms say about common uses, quoted with a link

No ads. No tracking. No affiliate links. No paid placements.

## Who it is for

- Students and indie developers looking for free hosting for a real project
- Anyone who has burned hours on a "free" tier that turned out to need a card, or vanished after a trial

## Data

Provider facts live in `data/providers/*.yaml` — one file per provider, plain text, easy to review and correct. Every fact carries a `source` and a `last_verified` date. Corrections are welcome as pull requests.

Example entry: `data/providers/hoody.yaml`.

## Website

`docs/` holds a small static site that renders the directory. It is plain HTML/CSS/JS with no build step and no backend, generated from the data by `scripts/build.py`. GitHub Pages publishes it from the main branch `/docs` folder. A dedicated server would later host the site plus a daily checker that flags dead links and changed terms pages.

## Contributing

1. Pick a provider you have actually tried.
2. Add or update its YAML file with facts you can source (link the terms/docs page).
3. Keep claims small and dated — write what you verified, not what you assume.

## License

- Code: MIT
- Data: CC BY 4.0 (attribute FreeTier Atlas and link the source)

## Acknowledgment

If this project ever receives sponsored infrastructure, the sponsor will be acknowledged here, on the website footer, and in the README — as agreed before the server is issued.
