# OxSAS 2027

Homepage for the Oxford Workshop on Agent Safety, Alignment and Security, 8–9 April 2027 at the Sultan Nazrin Shah Centre, Worcester College, Oxford.

A dependency-free static site using HTML, CSS and JavaScript. Colours follow the University of Oxford palette ([brand guidance](https://www.ox.ac.uk/about/the-university/brand/guidelines)): Oxford blue for type and dark bands, shell grey as the page canvas, and sky, lilac, peach, sage, dusk and sienna as accents. The site uses Newsreader for serif text and Roboto for sans-serif text, via Google Fonts.

## Preview

Run `python3 -m http.server 8000` from this directory and open http://localhost:8000.

## Build

Run `python3 scripts/build.py`. The generated `dist/` directory is ready for static hosting. Sites configuration is in `.openai/hosting.json`.

## Automatic publishing with GitHub Pages

The workflow in `.github/workflows/deploy-pages.yml` builds `dist/` and deploys it on every push to `main`. Merging a pull request into `main` also triggers publication. No personal deployment credentials are required.

Initial setup requires enabling **Settings → Pages → Source: GitHub Actions**. A private repository requires a GitHub plan that supports Pages; otherwise the repository must be public. Until Pages is enabled and the domain is moved, `oxsas.org` continues to use the existing Sites deployment.

After setup, collaborators can edit files locally or on GitHub, then commit to `main` or merge a pull request. Monitor publication under the repository's **Actions** tab. Only files copied by `scripts/build.py` are published; add new pages to that script. The workflow can also be run manually with **Run workflow**.

For the custom domain, first configure `oxsas.org` in GitHub Pages settings, then replace the existing Squarespace apex (`@`) A records with `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, and `185.199.111.153`. Preserve unrelated records, including email records. Enable **Enforce HTTPS** after GitHub issues the domain certificate. See [GitHub's custom domain instructions](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site).

## Editing

- `index.html`: hero, endorsements, about, speakers, attend/contribute cards, footer. The Speakers section is **hidden** (`hidden` attribute) until speakers are confirmed; remove the attribute to show it.
- `schedule.html`: the schedule page. It is **unlisted**: reachable at `/schedule.html`, marked `noindex`, and not shown in the homepage navigation. To publish it, remove `hidden` from the Schedule link in `index.html`'s navigation.
- `app.js`: the homepage speaker list (`speakers`, fill in `name`, `affiliation` and optionally `photo` as speakers confirm), both days' provisional programme, day tabs and the Call for Papers dialog.
- `style.css`: palette tokens at the top, then layout by section.
- `flyer.html`: one-page A4 print flyer using the homepage's copy, palette and photography (no speaker details). Run `python3 scripts/flyer.py` to render `flyer.pdf` with Google Chrome.
- `assets/`: photography and speaker placeholder; see `assets/SOURCES.md` for image credits.

Speakers, contact details, and the paper submission link remain to be confirmed. Thursday and Friday have separate schedules; Friday finishes with closing remarks at 16:10.

## Organisers

`organisers.html` contains the Core Organising Team. Add a card per person and keep named portrait files in `assets/organisers/` (for example, `nick-bishop.jpg`). Images are resized for web delivery; per-person `--portrait-scale`, `--portrait-origin`, and `--portrait-position` settings control the rectangular crop without altering the photo. Names and affiliations are always visible beneath each portrait. The grid has five columns on desktop and adapts to smaller screens.
