# Changelog

All notable changes to FreeTier Atlas, in reverse chronological order. Only
real, completed work is listed — no planned or projected items.

## 2026-12-21

- Added 3 providers: Supabase, Neon, PythonAnywhere (18 providers total).
  All facts verified against official pricing/docs pages; none deployed
  by us.
- Re-checked Nodaroo: free.nodaroo.com is still live and still sign-in
  via Discord; free conditions behind the sign-in were not re-verified;
  last_verified updated.

## 2026-12-14

- Added 3 providers: Google Cloud Free Tier, Vercel, Netlify (15 providers
  total). All facts verified against official pricing/docs pages; none
  deployed by us.
- Re-checked Faable: free-tier terms unchanged (up to 3 projects, bi.xs
  0.6 vCPU / 512 MB, 60 GiB-hours/month, 10 GB egress/month, 30-minute idle
  sleep, announced daily 4-hour rest window still not in effect);
  deployments clarified as 50 successful deployments per day per project;
  last_verified updated.

## 2026-12-07

- Added 3 providers: Oracle Cloud Free Tier, Fly.io, Serv00 (12 providers
  total). All facts verified against official pricing/docs/terms pages;
  none deployed by us.
- Serv00 terms explicitly forbid proxy, VPN and tunneling software — listed
  as a hosting entry only, not usable as a node.
- Re-checked Render: free-tier terms unchanged (15-minute spin-down, 750
  free instance hours/month, free Postgres expires after 30 days);
  last_verified updated.

## 2026-12-04

- Altare entry updated: the stopped sandbox was deleted and rebuilt as
  GitHub app modality-xray (Singapore, sg-sgp04), status Live with Xray
  26.11.9 running; VM-verified exit IP 172.241.7.167 (Singapore). Console
  Start still requires Discord linking, but the API start works without it.
- Altare entry corrected: server was created 2026-12-04 (Singapore,
  sg-sgp05) and is Stopped — starting requires Discord linking, which is
  blocked because the Discord account is already linked to an older Altare
  account; support emailed, awaiting reply.

## 2026-12-03

- Added 3 providers: VibeNest, Faable, Lixev (9 providers total).
- Mobile layout improvements: no horizontal overflow on narrow screens,
  better text wrapping for long links, and a 16px search box so iOS does not
  zoom on focus.
- README rewritten: live site link, how to use the directory, verification
  policy, and roadmap.
- Added a `verification` field to every provider entry, stating how each fact
  was checked (deployed by us vs docs reviewed).

## 2026-12-03

- Initial release: 6 providers (Hoody, Altare, Nodaroo, Royat, Voroa,
  Render).
- Site published on GitHub Pages at
  https://comelo625.github.io/freetier-atlas/.
- GoatCounter visitor statistics added (privacy-friendly, no personal data).
