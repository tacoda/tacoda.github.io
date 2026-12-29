# Hugo migration plan — tacoda.github.io

_Updated 2026-12-28._

Project migration runbook: `tacoda/.github/MIGRATE_PROJECT_SITE.md`. Post-deploy check: `tacoda/.github/scripts/verify-site.sh <repo> <subdomain>`.

## Status

- [x] **Phase 0 — baseline.** Working tree committed on `hugo-migration`; tag `pre-hugo` marks the pre-Hugo snapshot.
- [x] **Phase 1 — hub converted to Hugo.**
  - 39 content pages in `content/<slug>/` (initially front matter + raw HTML body); `content/moonlighting/` uses the `moonlighting` layout. **22 LETTERPRESS articles are now Markdown** (`content/<slug>/index.md`, see Phase 3).
  - Site `layouts/`: `index.html` (home SPA) and `404.html` render their original documents from `assets/home.html` / `assets/404.html`; `moonlighting.html` is the one bespoke document layout.
  - Local theme at `themes/tacoda-hugo-theme/`: shared document shell (`baseof.html`, `single.html`, `partials/head.html`) + 21 extracted CSS files (letterpress, podium decks, controlroom).
  - Static assets moved to `static/` (CNAME, favicon, images, `where-a-check-lives/{diagrams,check-table-template.md}`).
  - `tools/check-links.py` accepts `--root public`; `README.md` updated; `public/` gitignored.
  - Parity verified: all 41 page bodies match the pre-Hugo HTML, head metadata/stylesheets match, `index.html`/`404.html` are byte-identical, sample screenshots pixel-identical, internal link check passes.
- [ ] **Phase 2 — cutover.** Repo Settings → Pages → Source is now **GitHub Actions**; `.github/workflows/hugo.yml` is in place. PR #1 (`hugo-migration` → `main`) is ready for review; the `pull_request` workflow (build + link check) passes on the latest commit. (Open-refinery's separate Python CI fails on a pre-existing packaging error, missing `src/open_refinery/static` force-include; its Hugo `pages / build` job passes.) Deploy job is skipped on PRs and the `github-pages` environment only allows `main`, so deployment happens on merge.
- [~] **Phase 3 — shared theme extraction + project rollout.**
  - [x] Theme extracted to `https://github.com/tacoda/tacoda-hugo-theme` (`v1.0.0`, now pinning `v1.1.0`); hub now imports it as a Hugo module (`go.mod` / `go.sum`), local `themes/` removed, workflow sets up Go.
  - [x] Theme `v1.1.0`: PLEXUS CSS profiles (`landing.css`, `guide.css`, `docs.css`), home layout, richer head metadata (social image, twitter card, custom favicon, optional og:site_name).
  - [x] Reusable Pages workflow in `tacoda/.github` (`v1`); hub workflow calls `tacoda/.github/.github/workflows/hugo-pages.yml@v1`.
  - [ ] Starter template `tacoda/hugo-site-template`.
  - [x] Pilot: `keystone` migrated and deployed at https://keystone.tacoda.dev/ (PR `tacoda/keystone#13` merged; HTTPS enforced; `www.tacoda.dev/keystone/` redirects to the subdomain; `gh-pages` retired with tag `pre-hugo`; hub card/link updated; body, metadata and PLEXUS CSS verified byte-for-byte).
  - [x] `open-refinery` migrated at https://open-refinery.tacoda.dev/ (DAYLIGHT profile; PR #2 merged; HTTPS enforced; hub links updated; `gh-pages` retired with tag `pre-hugo`).
  - [x] `sigma` migrated at https://sigma.tacoda.dev/ (SEAFOAM profile; PR #2 merged; HTTPS enforced; hub card updated; `gh-pages` retired with tag `pre-hugo`; `_vendor` committed so Hugo builds without downloading the repo's Go module graph).
  - [x] `kiln` migrated at https://kiln.tacoda.dev/ (plexus/kiln profile; PR #1 merged; HTTPS enforced; hub card updated; legacy `main:/docs` Pages source switched to Actions; Hugo output set to `dist-site` so Vite's `public/` is untouched; reusable workflow `v1.1` adds `output_dir`).
  - [x] `ghola` migrated at https://ghola.tacoda.dev/ (8-page site: home + guides; PR #1 merged; HTTPS enforced; hub links updated; gh-pages retired with tag `pre-hugo`; body markup, CSS, attrs byte-identical).
  - [x] `gauge` migrated at https://gauge.tacoda.dev/ (single landing page; PR #1 merged; HTTPS enforced; hub links updated; gh-pages retired with tag `pre-hugo`; body/CSS byte-identical).
  - [x] `harbor` migrated at https://harbor.tacoda.dev/ (single landing page; PR #1 merged; HTTPS enforced; hub card updated; gh-pages retired with tag `pre-hugo`; body/CSS byte-identical; images copied).
  - [x] `caml` migrated at https://caml.tacoda.dev/ (single landing page; PR #2 merged; HTTPS enforced; hub card updated; gh-pages retired with tag `pre-hugo`; body/CSS byte-identical).
  - [x] `otto` migrated at https://otto.tacoda.dev/ (single landing page; PR #2 merged; HTTPS enforced; hub card updated; gh-pages retired with tag `pre-hugo`; body/CSS byte-identical).
  - [x] `reins` migrated at https://reins.tacoda.dev/ (single landing page; PR #2 merged; HTTPS enforced; hub card updated; gh-pages retired with tag `pre-hugo`; body/CSS byte-identical).
  - [x] `moonlighting` migrated at https://moonlighting.tacoda.dev/ (PR #1 merged; HTTPS enforced; duplicate hub page/layout/CSS removed; hub card updated; gh-pages retired with tag `pre-hugo`; body/CSS byte-identical).
  - [x] **Markdown authoring standard (theme v1.4.x):** `layouts/docs/*` PLEXUS docs layout (sidebar from `docs` pages, prose CSS, callout shortcode, markdown link render hook). `open-refinery#3` merged: its `docs/*.md` are mounted into `content/docs` via Hugo module mounts and published at https://open-refinery.tacoda.dev/docs/ (front matter added to source docs; landing page unchanged).
  - [x] **LETTERPRESS Markdown conversion (theme v1.5–v1.6):** `layouts/_default/letterpress.html` + Markdown render hooks and shortcodes preserve the current presentation: front matter for masthead/eyebrow/standfirst/signals/sections/chips/footer, `## Heading {#s-n}` section headings rendered by heading hook, shortcodes `takeaway`, `callout`, `tablewrap`, `sequence`, `chips`, `xref`, `pstyle`; code-block render hook for `code {caption=...}` (with `⟦dim⟧`/`⟦warn⟧`/`⟦block⟧`/`⟦pass⟧` markers) and `mermaid {caption=...}` diagrams (theme loads the mermaid module script when `mermaid: true`). `hugo.toml`: markdown allowed in `security.allowContent`; Goldmark `unsafe = true`; typographer disabled for typography parity.
  - [x] Converted **22 LETTERPRESS pages to Markdown** with normalized-DOM parity vs the pre-Hugo baseline: anatomy-of-a-charter, bisect-drill, cold-codebase, comprehension-standard, eval-loop, evidence-of-judgment, first-ninety-days, guardrails, harness, hiring-juniors, iii-blackboard, iii-event-sourcing, iii-for-otp-practitioners, iii-harness, junior-to-senior, mentors-playbook, migrating-without-lying, migration-harness, pi-harness, prompt-injection, reverse-review, seniority-ladder.
  - [x] Additional 9 converted with part-rule/TOC parts, pclass, olist/standard/price, theme-toggle tocbar, and main-wrapper support (theme v1.8.15): capability-ladder, factory-functions, keeping-capabilities-honest, layers-and-promotion, narrow-door, constraint-engineering, iii-nanoservices, factory, tools-of-the-trade. **31 LETTERPRESS pages now Markdown** with normalized-DOM parity.
  - [ ] Remaining 3 LETTERPRESS pages intentionally kept as HTML for now (interactive/embedded visual widgets): legacy-with-an-agent (inline SVG diagrams + page scripts), prime-agent-course (quiz/drill widgets), where-a-check-lives (worksheet app).

- [x] **Humanizer pass** over all 33 resource pages: scanned with the humanizer skill for its 34 patterns; no AI-vocabulary or promotional hits; rewrote 32 negative-parallelism/contrast constructions across 17 Markdown pages and 3 HTML pages while preserving the author's voice, structure, shortcodes, code blocks, and tables.
  - [x] **All 11 project sites migrated:** keystone, open-refinery, sigma, kiln, ghola, gauge, harbor, caml, otto, reins, moonlighting; all `gh-pages` branches retired with `pre-hugo` tags.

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
2. **Project rollout complete** — all 11 project sites live on subdomains via `tacoda/.github/MIGRATE_PROJECT_SITE.md`; remaining migration work is hub cutover (merge PR #1) and the 4 special LETTERPRESS pages.
3. **Starter template:** `tacoda/hugo-site-template` (config, sample content, `CNAME`, workflow call).
4. **Finish Markdown conversion:** add support for the remaining Letterpress pages listed above and convert them; keep DOM parity checks and screenshots.
6. **Later improvements:** consolidate the CSS profiles into shared style bases, convert hub SPA routes (`/about`, `/projects`, `/resources`) into real Hugo pages, add sitemap/RSS if wanted, add weekly link check.
