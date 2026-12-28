# tacoda.github.io

Personal site — built with [Hugo](https://gohugo.io/).

## Local preview

```sh
hugo server
```

## Build

```sh
hugo --destination public
python3 tools/check-links.py --root public \
  --allow /resources --allow /about --allow /projects \
  --allow /ghola/ --allow /gauge/ --allow /keystone/ \
  --allow /open-refinery/
```

## Layout

- `content/` — one page bundle per article/resource (`index.html` = front matter + raw body)
- `layouts/` — site-specific templates (home SPA, 404 bounce, moonlighting standalone)
- `github.com/tacoda/tacoda-hugo-theme` (Hugo module, pinned in `go.mod`) — shared house-style theme (CSS profiles + document shell)
- `static/` — CNAME, favicon, images, page assets
- `tools/check-links.py` — internal link checker

## Deploy

Pushes to `main` build and deploy through `.github/workflows/hugo.yml`.
Repository Settings → Pages → Source must be **GitHub Actions**.

See `HUGO_MIGRATION_PLAN.md` for the migration and shared-theme rollout plan.
