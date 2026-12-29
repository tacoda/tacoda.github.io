# Hugo migration plan — tacoda.github.io

_Updated 2026-12-28._

Project migration runbook: `tacoda/.github/MIGRATE_PROJECT_SITE.md`. Post-deploy check: `tacoda/.github/scripts/verify-site.sh <repo> <subdomain>`.

## Status

- [x] **Phase 0 — baseline.** Working tree committed on `hugo-migration`; tag `pre-hugo` marks the pre-Hugo snapshot.
- [x] **Phase 1 — hub converted to Hugo.**
  - 39 content pages in `content/<slug>/index.html` (front matter + raw HTML body); `content/moonlighting/` uses the `moonlighting` layout.
  - Site `layouts/`: `index.html` (home SPA) and `404.html` render their original documents from `assets/home.html` / `assets/404.html`; `moonlighting.html` is the one bespoke document layout.
  - Local theme at `themes/tacoda-hugo-theme/`: shared document shell (`baseof.html`, `single.html`, `partials/head.html`) + 21 extracted CSS files (letterpress, podium decks, controlroom).
  - Static assets moved to `static/` (CNAME, favicon, images, `where-a-check-lives/{diagrams,check-table-template.md}`).
  - `tools/check-links.py` accepts `--root public`; `README.md` updated; `public/` gitignored.
  - Parity verified: all 41 page bodies match the pre-Hugo HTML, head metadata/stylesheets match, `index.html`/`404.html` are byte-identical, sample screenshots pixel-identical, internal link check passes.
- [ ] **Phase 2 — cutover.** Repo Settings → Pages → Source is now **GitHub Actions**; `.github/workflows/hugo.yml` is in place. Draft PR #1 (`hugo-migration` → `main`) ran the `pull_request` workflow (build + link check): **passed**. Deploy job is skipped on PRs and the `github-pages` environment only allows `main`, so deployment happens on merge.
- [~] **Phase 3 — shared theme extraction + project rollout.**
  - [x] Theme extracted to `https://github.com/tacoda/tacoda-hugo-theme` (`v1.0.0`, now pinning `v1.1.0`); hub now imports it as a Hugo module (`go.mod` / `go.sum`), local `themes/` removed, workflow sets up Go.
  - [x] Theme `v1.1.0`: PLEXUS CSS profiles (`landing.css`, `guide.css`, `docs.css`), home layout, richer head metadata (social image, twitter card, custom favicon, optional og:site_name).
  - [x] Reusable Pages workflow in `tacoda/.github` (`v1`); hub workflow calls `tacoda/.github/.github/workflows/hugo-pages.yml@v1`.
  - [ ] Starter template `tacoda/hugo-site-template`.
  - [x] Pilot: `keystone` migrated and deployed at https://keystone.tacoda.dev/ (PR `tacoda/keystone#13` merged; HTTPS enforced; `www.tacoda.dev/keystone/` redirects to the subdomain; `gh-pages` retired with tag `pre-hugo`; hub card/link updated; body, metadata and PLEXUS CSS verified byte-for-byte).
  - [x] `open-refinery` migrated at https://open-refinery.tacoda.dev/ (DAYLIGHT profile; PR #2 merged; HTTPS enforced; hub links updated; `gh-pages` retired with tag `pre-hugo`).
  - [x] `sigma` migrated at https://sigma.tacoda.dev/ (SEAFOAM profile; PR #2 merged; HTTPS enforced; hub card updated; `gh-pages` retired with tag `pre-hugo`; `_vendor` committed so Hugo builds without downloading the repo's Go module graph).
  - [ ] Roll out remaining projects (next: `kiln`); retire `gh-pages` branches.

## Target architecture

| Question | Decision |
|---|---|
| Where do project docs live? | In each project repo (`docs/`), built with Hugo, changed in the same PR as code |
| What does `tacoda.github.io` own? | Personal hub, essays/resources, project cards — links out only |
| Project URLs | Subdomains: `keystone.tacoda.dev`, `sigma.tacoda.dev`, … |
| Styling | One house-style Hugo theme, extracted from `themes/tacoda-hugo-theme` to a versioned module repo (`github.com/tacoda/tacoda-hugo-theme`) |
| Deploy | GitHub Actions per repo calling one reusable workflow; merge to `main` deploys; retire `gh-pages` branches |
| Link safety | PR link checks in every repo + weekly scheduled link check on the hub |
| Build | Hugo 0.173.x, Markdown for project docs, raw HTML content only where a bespoke page requires it |

### Subdomain map

`www.tacoda.dev` hub · `keystone.tacoda.dev` · `open-refinery.tacoda.dev` · `sigma.tacoda.dev` · `kiln.tacoda.dev` · `ghola.tacoda.dev` · `gauge.tacoda.dev` · `harbor.tacoda.dev` · `caml.tacoda.dev` · `otto.tacoda.dev` · `reins.tacoda.dev` · `moonlighting.tacoda.dev`

- DNS: wildcard `*.tacoda.dev CNAME tacoda.github.io` added and verified 2026-12-28 (explicit records such as `blog.tacoda.dev` keep precedence), plus existing apex/www records.
- Each project repo commits `static/CNAME` and sets its Pages custom domain once; TLS is automatic.
- Hub adds a redirect page (`layout: redirect`) for every former `/project/` path when that project moves.
- `keystone` is the pilot: move its three-page `gh-pages` site (index, guide, docs) and its `docs/` markdown onto Hugo at `keystone.tacoda.dev`, add the hub redirect, retire `gh-pages`.
- `moonlighting` follows later (removing its duplicate hub page when its project site takes over `moonlighting.tacoda.dev`).

### Recommended style per site

| Site | Style |
|---|---|
| Hub | AURORA home + LETTERPRESS articles + PODIUM decks (current look) |
| keystone, open-refinery, kiln, ghola | PLEXUS |
| sigma, harbor | SEAFOAM |
| caml | LEDGER |
| otto | LETTERPRESS |
| reins | NEBULA |
| moonlighting | DAYLIGHT or SEAFOAM |

## Phase 1 details (done)

- HTML content files use Hugo's `[security] allowContent = ['^text/html$']` setting so bodies pass through unchanged.
- Front matter fields: `title`, `seo_title`, `description`, `social_title`, `social_description`, `twitter_description`, `og_type`, `author`, `voice_*`, `fonts`, `styles`, optional `no_favicon`.
- CSS lives in `themes/tacoda-hugo-theme/assets/css/` keyed by semantic name; per-page order is preserved through the `styles` array. No minification yet.
- The LETTERPRESS contents index (`<details class="toc">`) replaces the old rail nav; `styles/letterpress.md` and `AGENTS.md` document it.
- `assets/home.html` and `assets/404.html` are rendered through `resources.Get … | safeHTML` so the home SPA and 404 bounce stay byte-identical (Hugo otherwise strips template comments and injects a generator meta tag).

## Next steps

1. **Hub cutover:** merge draft PR #1 (`hugo-migration` → `main`) when ready; verify `www.tacoda.dev`, `/resources` bounce, `/about`, `/projects`, and project links.
2. **Roll out remaining projects** using `tacoda/.github/MIGRATE_PROJECT_SITE.md` — next: `kiln` (`kiln.tacoda.dev`, PLEXUS). Then ghola, gauge, harbor, caml, otto, reins, moonlighting.
3. **Starter template:** `tacoda/hugo-site-template` (config, sample content, `CNAME`, workflow call).
4. **Later improvements:** consolidate the CSS profiles into shared style bases, convert hub SPA routes (`/about`, `/projects`, `/resources`) into real Hugo pages, add sitemap/RSS if wanted, add weekly link check.
