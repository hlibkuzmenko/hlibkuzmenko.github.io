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

## GitHub Pages
The portfolio is hosted from the `docs/` folder of the `main` branch at https://hlibkuzmenko.com. Keep `docs/CNAME` and `docs/.nojekyll` intact. Regenerate the HTML and commit the updated source and generated pages when making changes.
