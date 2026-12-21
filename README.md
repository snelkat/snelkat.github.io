# snelkat.github.io

The website of [snelkat](https://github.com/gijzelaerr/snelkat), served at https://snelkat.github.io/.

Plain HTML and one stylesheet, no build step (`.nojekyll` turns Jekyll off). Preview with
`python -m http.server` in this folder.

- `index.html`: the landing page.
- `news/`: release announcements; add each new post to `news/index.html`, the News list on
  `index.html` and `feed.xml`.
- `assets/`: the stylesheet, the logo files (copied from `docs/logo/` in the snelkat repository)
  and the ESO 137-006 showcase image (`research/eso137-showcase.md` there).

The documentation itself lives in the snelkat repository and is built to https://pythonic.nl/snelkat/.
Numbers and claims on these pages follow that repository's README and CHANGELOG; change them there
first.
