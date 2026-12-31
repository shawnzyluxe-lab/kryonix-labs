# Kryonix Labs — website & brand kit

Live site: https://kryonixlabs.com

Static landing site for Kryonix Labs, the decision-intelligence technology company behind Zyven (early access), Aegis Alpha (internal research system) and Vantav (paused).

- `index.html`, `styles.css` — main landing page
- `investor.html` — investor snapshot page
- `brand/` — logo, wordmark, brand guidelines (`BRAND.md`), one-pager (`ONE_PAGER.md`) and investor one-pager (`INVESTOR_ONE_PAGER.md`)

## Deploy

Pushes to `main` are deployed automatically to GitHub Pages at https://kryonixlabs.com.

## Landing sign-in

Run the static routing checks with `python3 -B -m unittest discover -s tests -v`.
Before merging, a maintainer must add `sign-in.html` to the `cp` allowlist in
`.github/workflows/pages.yml` so GitHub Pages publishes the chooser. The bot token
lacks the `workflow` scope required to make that update.
Release the chooser only after Kryonix OS and its Access policy are live (plan Phase 2).
To roll back a released chooser, revert the Phase 4 website commit and its Pages
allowlist update together, before rolling back any upstream OS phase. This restores
the previous direct Portal links.
The website change has no schema, data, DNS or Access changes to reverse.
