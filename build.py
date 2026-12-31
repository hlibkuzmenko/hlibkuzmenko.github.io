"""Generate the static portfolio from projects.json. No third-party dependencies."""
from pathlib import Path
import json
import math
from html import escape as e

root=Path(__file__).resolve().parent
dist=root/'docs'
projects=json.loads((root/'projects.json').read_text())
image_dimensions=json.loads((root/'image-dimensions.json').read_text())
(dist/'projects').mkdir(parents=True,exist_ok=True)

def render_page(title, body, prefix='', description='Mechanical and aerospace engineering portfolio of Hlib Kuzmenko.'):
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{e(description)}"><meta name="robots" content="noindex,nofollow"><title>{e(title)}</title><link rel="stylesheet" href="{prefix}assets/site.css"></head>
<body><a href="#main" class="skip">Skip to content</a>
<header class="header"><nav class="wrap nav" aria-label="Main navigation"><a class="mark" href="{prefix}index.html"><span class="monogram" aria-hidden="true">HK</span>Hlib Kuzmenko</a><div class="links"><a href="{prefix}index.html#projects">Projects</a><a href="{prefix}index.html#research">Research</a><a href="{prefix}index.html#about">About</a><a class="nav-resume" href="{prefix}index.html#resume">Résumé &amp; CV</a></div></nav></header>
<main id="main">{body}</main>
<footer class="footer"><div class="wrap footer-inner"><div><strong>Hlib Kuzmenko</strong><p>Mechanical Engineering · University of Maine</p></div><a href="{prefix}index.html">Portfolio home</a></div></footer>
</body></html>'''

def media(project,prefix='',home=False):
    if home and project.get('homeCover') == 'in-progress':
        return '<div class="progress-cover"><strong>In Progress</strong></div>'
    if project.get('image'):
        return f'<img class="project-image{" contain-image" if project.get("thumbnailFit")=="contain" else ""}" src="{prefix}{e(project["image"])}" alt="{e(project.get("imageAlt",project["title"]))}" loading="lazy">'
    if project.get('status') == 'In progress':
        return '<div class="progress-cover"><strong>In Progress</strong></div>'
    return f'<div class="placeholder"><span class="placeholder-icon" aria-hidden="true"></span><span class="photo-label">{e(project["imageLabel"])}</span><small>Image placeholder</small></div>'

def figure(asset, prefix="../", css="project-figure"):
    url=prefix+e(asset["image"])
    size = image_dimensions.get(asset["image"])
    dims = f' width="{size[0]}" height="{size[1]}" style="aspect-ratio:{size[0]}/{size[1]}"' if size else ""
    return f'<figure class="{css}"><a href="{url}" target="_blank" rel="noopener"><img src="{url}" alt="{e(asset["alt"])}"{dims} loading="lazy"></a><figcaption>{e(asset["caption"])}</figcaption></figure>'

def gallery_rows(assets, columns=2, css=""):
    """Equal natural image heights: distribute row width by each image's aspect ratio."""
    rows=[]
    for i in range(0,len(assets),columns):
        group=assets[i:i+columns]
        ratios=[image_dimensions[a["image"]][0]/image_dimensions[a["image"]][1] for a in group]
        tracks=" ".join(f"minmax(0,{ratio:.8f}fr)" for ratio in ratios)
        rows.append(f'<div class="gallery-row {css}" style="--gallery-columns:{tracks}">'+''.join(figure(a) for a in group)+'</div>')
    return '<div class="gallery-rows">'+''.join(rows)+'</div>'

def contribution_figure(config):
    # HTML labels and CSS leader arrows, anchored to the original photograph.
    # All layout positions use a shared 1200 x 600 virtual canvas.
    W, H = 1200, 600
    photo_left, photo_top, photo_width = .19*W, .035*H, .62*W
    photo_height = photo_width*.75
    labels, leaders = [], []
    for item in config["callouts"]:
        left = item["side"] == "left"
        sx, sy = (.175 if left else .825)*W, item["y"]/100*H
        tx = photo_left + item["target"][0]/100*photo_width
        ty = photo_top + item["target"][1]/100*photo_height
        length = math.hypot(tx-sx,ty-sy)
        angle = math.degrees(math.atan2(ty-sy,tx-sx))
        leaders.append(f'<span class="contribution-leader" aria-hidden="true" style="left:{sx/W*100:.3f}%;top:{sy/H*100:.3f}%;width:{length/W*100:.3f}%;transform:rotate({angle:.3f}deg)"></span>')
        labels.append(f'<div class="contribution-callout {item["side"]}" style="top:{item["y"]}%"><strong>{e(item["title"])}</strong><span>{e(item["detail"])}</span></div>')
    return f'<section class="schematic-section"><h2>My contributions to the wind tunnel</h2><figure class="contribution-figure"><div class="contribution-scroll" tabindex="0" aria-label="Annotated wind tunnel photograph, horizontally scrollable on smaller screens"><div class="contribution-canvas"><img src="../{e(config["image"])}" alt="{e(config["alt"])}" loading="lazy">{"".join(leaders)}{"".join(labels)}</div></div><figcaption>{e(config["caption"])}</figcaption></figure></section>'

def tags(project):
    return '<div class="tags">'+''.join(f'<span class="tag">{e(t)}</span>' for t in project['categories'])+'</div>'

def project_meta(p):
    return ' · '.join(filter(None, (p.get('year'), p.get('subtitle'))))

def card(p):
    return f'''<a class="card" href="projects/{p['id']}.html" data-categories="{e('|'.join(p['categories']))}">
    {media(p,home=True)}<div class="card-body"><span class="meta">{e(project_meta(p))}</span><h3>{e(p['title'])}</h3><p>{e(p['summary'])}</p>{tags(p)}<div class="card-footer"><span>{e(p['status'])}</span><strong>View project</strong></div></div></a>'''

cats=['All','Aerospace','Fluid & thermal systems','Mechanical design','Instrumentation & controls','Manufacturing']
buttons=''.join(f'<button class="filter" type="button" data-filter="{e(c)}" aria-pressed="{str(c=="All").lower()}">{e(c)}</button>' for c in cats)
cards=''.join(card(p) for p in projects)
hero_p=next(p for p in projects if p['id']=='adl-wind-tunnel-construction')
home=f'''
<section class="hero"><div class="wrap hero-inner"><div>
<p class="eyebrow">Mechanical Engineering | Aerospace Concentration</p>
<h1>Hlib<br><span>Kuzmenko.</span></h1>
<p>Mechanical engineering student with a concentration in aerospace engineering and a minor in mathematics.</p>
<div class="actions"><a class="button" href="#projects">Explore projects</a><a class="button alt" href="#about">About me</a></div>
</div><div class="hero-panel">{media(hero_p,home=True)}<h3>Wind Tunnel Design and Construction</h3><p>Featured project · {e(hero_p['year'])} · Wind tunnel development and flow conditioning</p><div class="actions" style="margin-top:1rem"><a href="projects/adl-wind-tunnel-construction.html" class="button alt">View case study</a></div></div></div></section>
<div class="wrap stats"><div class="stat"><strong>University of Maine</strong><span>B.S. Mechanical Engineering</span></div><div class="stat"><strong>May 2027</strong><span>Expected graduation</span></div><div class="stat"><strong>Research experience</strong><span>Experimental fluid mechanics and aerodynamics</span></div></div>
<section class="section wrap" id="projects"><div class="section-head"><div><h2>Engineering projects</h2><p>Selected research, design, analysis and hands-on fabrication work.</p></div></div>
<div class="filters" aria-label="Filter projects">{buttons}</div><div class="search"><input id="project-search" type="search" placeholder="Search projects" aria-label="Search projects"><span id="project-count" class="count" aria-live="polite">{len(projects)} projects</span></div>
<div class="grid">{cards}</div><p class="empty" id="no-results" hidden>No projects match your search. Try another category or keyword.</p><script src="assets/filter.js" defer></script></section>
<section class="section research" id="research"><div class="wrap"><div class="section-head"><div><h2>Research &amp; publications</h2><p>Research presentations, conference contributions and ongoing experimental work.</p></div></div>
<div class="output-grid"><article class="output"><span class="meta">University of Maine Student Symposium · April 2025</span><h3>Wind Tunnel Design Modifications for Enhanced Droplet-Laden Wake Studies</h3><p>Hlib Kuzmenko, Saravanan Bhaskaran, Braeden Pridgeon, and Dr. Amrit Verma.</p><a class="poster-preview" href="assets/research/wemo-symposium-poster.pdf" target="_blank" rel="noopener"><img src="assets/research/wemo-symposium-poster.png" alt="Preview of the original WEMO Lab research poster" loading="lazy"></a><div class="actions"><a class="button alt" href="assets/research/wemo-symposium-poster.pdf" target="_blank" rel="noopener">Open poster PDF</a><a class="button alt" href="projects/flow-conditioning.html">View project</a></div></article><article class="output"><span class="meta">APS Division of Fluid Dynamics · November 2024 · Co-author</span><h3>Characterizing Turbulence in the Background Flow and Wake of a Stationary Porous Disk: A Two-phase Wind Tunnel Study Under Dry Conditions</h3><p>A. S. Verma, A. Codjo, T. Bay, <strong>H. Kuzmenko</strong>, E. Shukuru, and A. Goupee.</p><p><em>Bulletin of the American Physical Society</em>, 77th Annual Meeting of the Division of Fluid Dynamics, Salt Lake City, UT, Nov. 24–26, 2024. Poster C13.6, presented Nov. 24 by A. S. Verma.</p><h4>Abstract summary</h4><p>The study establishes dry-flow reference measurements for future investigations of how airborne droplets influence offshore wind turbine wakes. The team developed a wind tunnel for two-phase experiments and evaluated the impact of flow-conditioning hardware using constant-temperature hot-wire anemometry and two-dimensional CFD. Measurements of turbulence upstream of and downstream from a stationary porous disk were compared to characterize its near and far wake.</p><div class="actions"><a class="button alt" href="https://meetings-archive.aps.org/dfd/2024/c13/6" target="_blank" rel="noopener">Read full abstract at APS</a><a class="button alt" href="https://composites.umaine.edu/publication/characterizing-turbulence-in-the-background-flow-and-wake-of-a-stationary-porous-disk-a-two-phase-wind-tunnel-study-under-dry-conditions/" target="_blank" rel="noopener">UMaine publication record</a></div></article></div>
</div></section>
<section class="section wrap" id="about"><div class="about-grid">
<div><h2>About me</h2>
<p>I am an international student from Ukraine at the University of Maine, where I currently study mechanical engineering with a concentration in aerospace engineering and a minor in mathematics.</p>
<p>My interests include aircraft design, experimental aerodynamics, propulsion and thermal management. What I enjoy most about engineering is turning an idea into a working physical system. My research at UMaine has included wind tunnel development, experimental instrumentation and the design of an automated angle-of-attack adjustment mechanism. I am currently designing an experimental test rig to investigate oil jet impingement heat transfer for electric motor cooling applications.</p>
<p>Outside of research, I co-lead the wing team of the American Institute of Aeronautics and Astronautics (AIAA) student chapter and serve as vice president of Students for the Exploration and Development of Space (SEDS), where I have contributed to the chapter’s rocketry program. I also work as a resident assistant, overseeing a community of first-year students and mentoring incoming resident assistants.</p></div>
<div class="skills-list"><h2>Skills</h2>
<div class="skill-group"><strong>Design &amp; analysis</strong><p>Aircraft design and performance analysis, aerodynamic and structural load calculations, fluid system analysis</p></div>
<div class="skill-group"><strong>Experimental engineering</strong><p>Wind tunnel testing, hot-wire anemometry, experimental apparatus development, calibration</p></div>
<div class="skill-group"><strong>CAD &amp; fabrication</strong><p>SolidWorks, engineering drawings, 3D printing</p></div>
<div class="skill-group"><strong>Electronics &amp; programming</strong><p>MATLAB, C, Arduino, electronic circuit prototyping</p></div>
<div class="skill-group"><strong>Certification</strong><p>SOLIDWORKS CAD Design Associate (CSWA), 2025</p></div>
<div class="skill-group"><strong>Languages</strong><p>English, Ukrainian, Russian</p></div>
</div></div>
<div class="resume-box" id="resume"><div><h3>Résumé &amp; CV</h3><p>Academic CV and industry résumé.</p></div><div><a class="button alt" href="assets/documents/Hlib-Kuzmenko-Resume.pdf" target="_blank" rel="noopener">Industry résumé (PDF)</a> <a class="button alt" href="assets/documents/Hlib-Kuzmenko-CV.pdf" target="_blank" rel="noopener">Academic CV (PDF)</a></div></div></section>
'''
(dist/'index.html').write_text(render_page('Hlib Kuzmenko | Engineering Portfolio',home),encoding='utf-8')
for i,p in enumerate(projects):
    approach='<ul>'+''.join(f'<li>{e(a)}</li>' for a in p['approach'])+'</ul>' if p['approach'] else '<p>Engineering approach and design decisions to be documented.</p>'
    metrics='<h2>Project parameters</h2><div class="metrics">'+''.join(f'<div class="metric"><strong>{e(v)}</strong><span>{e(l)}</span></div>' for v,l in p['metrics'])+'</div>' if p['metrics'] else ''
    docs = "".join(f'<a class="document document-link" href="../{e(d["path"])}" target="_blank" rel="noopener"><strong>{e(d["title"])}</strong><small>Open PDF</small></a>' for d in p.get("documentLinks",[]) if (dist/d["path"]).is_file())
    supporting = '<h2>Supporting materials</h2>'+docs if docs else ''
    main_media = figure({"image":p["image"],"alt":p.get("imageAlt",p["title"]),"caption":p["imageCaption"]}) if p.get("imageCaption") else media(p,"../")
    if p.get("detailLead"):
        main_media = figure(p["detailLead"], css="project-figure sequence-lead")
    gallery_assets = p.get("gallery",[])
    top_gallery = ""
    if p["id"] in ("droplet-detector", "stirling-engine", "seds-rocketry", "manufacturing-pressure-vessel") and gallery_assets:
        lead_asset = p.get("detailLead") or {"image":p["image"],"alt":p.get("imageAlt",p["title"]),"caption":p["imageCaption"]}
        top_gallery = gallery_rows([lead_asset,gallery_assets[0]],css="top-photo-row")
        main_media = ""
        gallery_assets = gallery_assets[1:]
    gallery = "".join(figure(a) for a in gallery_assets)
    gallery_heading = {"dbf-capstone":"Wing CAD views"}.get(p["id"])
    if gallery_heading and gallery:
        gallery = '<h2>'+e(gallery_heading)+'</h2><div class="sidebar-gallery">'+gallery+'</div>'
    photo_sections = ""
    for section in p.get("photoSections", []):
        groups = "".join(gallery_rows(g["photos"],1 if g["layout"]=="wide" else 2) for g in section["groups"])
        photo_sections += f'<section class="schematic-section sequence-section"><h2>{e(section["title"])}</h2>{groups}</section>'

    sidebar_content = gallery+metrics+supporting if p["id"] == "manufacturing-pressure-vessel" else metrics+gallery+supporting
    sidebar = f'<aside class="detail-side">{sidebar_content}</aside>' if sidebar_content else ''
    detail_style = ''
    detail_class = "detail-grid"
    if p["id"] == "adl-wind-tunnel-construction":
        detail_class += " full-width-detail"
    if p["id"] == "flow-conditioning":
        photo_sections = photo_sections.replace('class="schematic-section sequence-section"', 'class="schematic-section sequence-section flow-sequence"')
    schematic = '<div class="schematic-section"><h2>Electrical schematic</h2>'+figure(p["schematic"],css="project-figure schematic-figure")+'</div>' if p.get("schematic") else ''
    full_gallery_items = ''.join(figure(a) for a in p.get("fullGallery",[]))
    if p.get("fullGalleryLayout") in ("paired", "triplet"):
        full_gallery_items = gallery_rows(p["fullGallery"],3 if p["fullGalleryLayout"]=="triplet" else 2)
    if p.get("fullGalleryLayout") == "paired-plus-wide":
        items = p["fullGallery"]
        full_gallery_items = gallery_rows(items[:2])+'<div class="wide-gallery-detail">'+''.join(figure(a) for a in items[2:])+'</div>'
    full_gallery = '<div class="schematic-section"><h2>'+e(p.get('fullGalleryTitle','Exploded CAD view'))+'</h2>'+full_gallery_items+'</div>' if p.get("fullGallery") else ''
    drawings = '<div class="schematic-section"><h2>Engineering drawings</h2>'+gallery_rows(p["drawings"],3)+'</div>' if p.get("drawings") else ''
    comparison = ''
    if p.get('comparison'):
        c = p['comparison']
        headings = ''.join(f'<th scope="col">{e(h)}</th>' for h in c['headers'])
        rows = ''.join('<tr><th scope="row">'+e(row[0])+'</th>'+''.join(f'<td>{e(v)}</td>' for v in row[1:])+'</tr>' for row in c['rows'])
        comparison = f'<section class="schematic-section"><h2>{e(c["title"])}</h2><p class="comparison-note">{e(c["note"])}</p><div class="comparison-wrap"><table class="comparison-table"><thead><tr>{headings}</tr></thead><tbody>{rows}</tbody></table></div></section>'
    contribution = contribution_figure(p["contributionFigure"]) if p.get("contributionFigure") else ""
    installed_gallery = '<section class="schematic-section"><h2>Installed mechanism</h2>'+gallery_rows(p["installedGallery"])+'</section>' if p.get("installedGallery") else ""
    prev_p=projects[(i-1)%len(projects)]
    next_p=projects[(i+1)%len(projects)]
    body=f'''<section class="detail-head"><div class="wrap"><a class="back" href="../index.html#projects">All engineering projects</a><p class="eyebrow">{e(project_meta(p))}</p><h1>{e(p['title'])}</h1><p>{e(p['summary'])}</p>{tags(p)}<p class="detail-note">{e(p['status'])}</p></div></section>
<section class="section wrap">{top_gallery}<div class="{detail_class}"{detail_style}><div class="detail-content">{main_media}<h2>Objective</h2><p>{e(p['objective'])}</p><h2>My contribution</h2><p>{e(p['role'])}</p><h2>Engineering approach</h2>{approach}<h2>Outcome &amp; current status</h2><p>{e(p['outcome'])}</p></div>{sidebar}</div>{contribution}{schematic}{installed_gallery}{full_gallery}{photo_sections}{drawings}{comparison}<nav class="related" aria-label="Project navigation"><a class="previous-project" href="{prev_p['id']}.html" rel="prev"><span>Previous project</span>{e(prev_p['title'])}</a><a class="next-project" href="{next_p['id']}.html" rel="next"><span>Next project</span>{e(next_p['title'])}</a></nav></section>'''
    (dist/'projects'/f"{p['id']}.html").write_text(render_page(p['title']+' | Hlib Kuzmenko',body,'../',p['summary']),encoding='utf-8')
(dist/'.nojekyll').touch()
print(f'Generated {len(projects)} project pages and homepage.')
