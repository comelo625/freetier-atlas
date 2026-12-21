# FreeTier Atlas

**Live site: https://comelo625.github.io/freetier-atlas/**

An open, sourced directory of free-tier cloud hosting offers — so developers and students can find honest free hosting for non-commercial projects, with verified facts instead of marketing claims.

**Status:** live, 18 providers listed, updated weekly. No users yet — see the roadmap below before applying for any hosting grant with this project.

## How to use it

Open the site and type in the search box: a provider name, a region
("Tokyo", "EU"), or a constraint ("card", "no card"). Every entry lists the
same facts:

- resources (CPU / RAM / disk / bandwidth)
- regions
- whether a card, phone, or KYC is required
- expiry / renewal rules
- what the terms say about common uses, quoted with a link
- **how it was verified** — deployed and tested by us, or docs and terms
  reviewed (see below)

No ads. No tracking of personal data (visits are counted with GoatCounter,
which stores no personal information). No affiliate links. No paid
placements.

## Verification policy

Every fact carries a `source` and a `last_verified` date. The `verification`
field on each entry says how it was checked:

- **Deployed and tested by us** — we actually signed up and tried it.
- **Docs and terms reviewed** — we read the official pricing/docs/terms
  pages but have not deployed there.

We record enforcement actions with their dates, even when the terms text
says something else — the action is what counts. Corrections are welcome as
pull requests; a wrong fact fixed quickly is the whole point of this project.

## Who it is for

- Students and indie developers looking for free hosting for a real project
- Anyone who has burned hours on a "free" tier that turned out to need a
  card, or vanished after a trial

## Data

Provider facts live in `data/providers/*.yaml` — one file per provider,
plain text, easy to review and correct.

Example entry: `data/providers/hoody.yaml`.

## Website

`docs/` holds a small static site that renders the directory. It is plain
HTML/CSS/JS with no build step and no backend, generated from the data by
`scripts/build.py`. GitHub Pages publishes it from the main branch `/docs`
folder. A dedicated server would later host the site plus a daily checker
that flags dead links and changed terms pages.

## Contributing

1. Pick a provider you have actually tried.
2. Add or update its YAML file with facts you can source (link the
   terms/docs page).
3. Keep claims small and dated — write what you verified, not what you
   assume.

See [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md) and
[CHANGELOG.md](CHANGELOG.md) for the full history of real, completed work.

## Roadmap

- Weekly: add 2–3 verified providers; re-check older entries.
- Monthly: re-verify links and free-tier terms for every entry.
- When the project has real users: apply for sponsored infrastructure
  (see the application checklist in the project plan). Until then, no grant
  applications.

## License

- Code: MIT
- Data: CC BY 4.0 (attribute FreeTier Atlas and link the source)

## Acknowledgment

If this project ever receives sponsored infrastructure, the sponsor will be
acknowledged here, on the website footer, and in the README — as agreed
before the server is issued.
