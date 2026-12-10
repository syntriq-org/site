# Sentrilis™ public website

A standalone commercial presentation site, separate from the product source. Plain HTML, CSS and JavaScript; no runtime dependencies, analytics cookies or build tooling.

## Local preview

Run `python3 -m http.server 8080` from this directory. Open `http://localhost:8080`.

## Validation

Run `node --check app.js` and `python3 scripts/validate.py`.

## GitHub Pages

In repository Settings → Pages, select **GitHub Actions** as the source. The `Validate and deploy website` workflow validates every push/PR and deploys pushes to `main`. Deployment URL is configured by the organization.

Only root HTML pages, style.css, app.js, sitemap.xml, insights and assets are included in the deployment. Relative URLs support both the `/site/` project path and a future custom domain.

## Brand and content

Midnight navy `#090f1a`, teal `#20bbae`, cyan `#31c3ea`. The official Sentrilis™ logo is stored locally in assets/sentrilis-logo.png and displayed with its ™ word mark; the hero artwork was generated for this site. The multi-size ICO favicon uses the full Sentrilis™ wordmark. Assets are stored locally in WebP format.

The Studio interaction is an illustrative concept, not a product screenshot or live application. Product articles distinguish the IDE prototype and local services from application-host and production responsibilities. Do not add unverified customer, performance, certification or production-readiness claims.

The header shrinks after 35px of scrolling. Entrance motion respects `prefers-reduced-motion`; content remains visible without JavaScript. Navigation and Studio tabs support keyboard use. No lead form is shown until a real contact destination is supplied; the CTA links to the organization.

## Editorial source and contracts

Public pages are authored in the root HTML files and `insights/`. When adding a page, update the shared navigation, `sitemap.xml`, metadata and internal links. `content/articles.json` supplies the exact infographic source data; `scripts/build_content.py` regenerates SVG diagrams without rewriting public pages. Export PNGs using `bash scripts/render_diagrams.sh` with Inkscape installed. GitHub validates diagram output, public links and asset integrity before deploying. See `docs/product-site-plan.md`, `docs/editorial-guide.md` and `docs/ai-integration-contracts.md`.

## Source verification

The site copy was compared with the local IDE repository at `773143f`. The IDE is a prototype: browser workspace files are virtual, the data runtime is supplied separately, process execution needs a host, and synthetic simulations use configured substitutes. Recheck implementation and boundaries against the IDE source when updating product claims. `docs/ai-integration-contracts.md` is a historical design specification, not a description of the current assistant integration.
