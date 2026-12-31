# Hlib Kuzmenko — Engineering Portfolio

A buildless, static portfolio using plain HTML, CSS and JavaScript. All pages use relative links and can be served from a GitHub Pages repository subpath. No accounts, third-party scripts, APIs, or external dependencies are needed.

## Preview locally
Open `docs/index.html` in your browser, or run `python3 -m http.server 8000 --directory docs` and visit http://localhost:8000.

## Maintain the portfolio
- Edit `projects.json` to add, reorder, or update individual projects, summaries, categories, status, parameters, details and supporting material labels.
- Run `python3 build.py` to regenerate the homepage and project pages. For an image, add an `image` path (relative to dist, e.g. `assets/wing.jpg`) and `imageAlt` to the relevant project, and put the file there.
- Edit `build.py` to update About, education, résumé links, research outputs, or the project page template.
- Edit `docs/assets/site.css` for styling and `docs/assets/filter.js` for filter interactions.
- Confirm permission for unpublished research, team photos, CAD, and reports. Verify all claims and dates before public sharing.

## GitHub Pages (when ready)
Copy the contents of `docs/` (including `.nojekyll`) into a GitHub Pages publishing directory or use your preferred GitHub Actions workflow. Alternatively place the contents in a `docs/` folder and configure Pages to deploy from that branch and folder. Remove the prototype's noindex meta tag in the generator when you intentionally want indexing and regenerate. Do not make the repository or site public until reviewed.
