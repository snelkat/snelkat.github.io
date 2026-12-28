# snelkat.github.io

The website of [snelkat](https://github.com/gijzelaerr/snelkat), served at https://snelkat.github.io/.

The website is plain HTML and one stylesheet (`.nojekyll` turns Jekyll off). Preview with
`python -m http.server` in this folder (the `/docs/` links work only on the deployed site).

- `index.html`: the landing page.
- `news/`: release announcements; add each new post to `news/index.html`, the News list on
  `index.html` and `feed.xml`.
- `assets/`: the stylesheet, the logo files (copied from `docs/logo/` in the snelkat repository)
  and the ESO 137-006 showcase image (`research/eso137-showcase.md` there).

The documentation (guides, tutorials, API reference) is written in the snelkat repository's `docs/` and
built into `/docs/` of this site by `.github/workflows/pages.yml`, from snelkat's latest release tag (so the docs match `pip install snelkat`): on every push
here, nightly, by hand, and after each push to snelkat's `main` when that repository has the secret
`SNELKAT_SITE_TOKEN`. Pages source: GitHub Actions. Do not commit a `docs/` folder here; the workflow
replaces it.
Numbers and claims on these pages follow that repository's README and CHANGELOG; change them there
first.
