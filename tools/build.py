#!/usr/bin/env python3
"""Build the static bilingual personal website from site.json."""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))
UI = DATA["ui"]

ICONS = {
    "arrow-up-right": '<path d="M7 17 17 7"/><path d="M8 7h9v9"/>',
    "arrow-down": '<path d="M12 4v15"/><path d="m6 13 6 6 6-6"/>',
    "arrow-up": '<path d="M12 20V4"/><path d="m6 10 6-6 6 6"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7.5 8 5.7 8-5.7"/>',
    "code": '<path d="m8 6-6 6 6 6"/><path d="m16 6 6 6-6 6"/>',
    "id-card": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><circle cx="8.5" cy="11" r="1.8"/><path d="M5.8 16c.5-1.6 1.5-2.3 2.7-2.3s2.2.7 2.7 2.3"/><path d="M14 10h4"/><path d="M14 14h3"/>',
    "graduation": '<path d="m2.5 9.5 9.5-5 9.5 5-9.5 5z"/><path d="M6.5 11.8V16c2.2 2.2 8.8 2.2 11 0v-4.2"/><path d="M21.5 9.5V15"/>',
    "atom": '<circle cx="12" cy="12" r="1.5" fill="currentColor" stroke="none"/><ellipse cx="12" cy="12" rx="9.5" ry="4.2"/><ellipse cx="12" cy="12" rx="9.5" ry="4.2" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="9.5" ry="4.2" transform="rotate(120 12 12)"/>',
    "book": '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H11v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M20 5.5A2.5 2.5 0 0 0 17.5 3H13v15h4.5a2.5 2.5 0 0 1 2.5 2.5z"/>',
    "network": '<circle cx="5" cy="12" r="2.2"/><circle cx="19" cy="5" r="2.2"/><circle cx="19" cy="19" r="2.2"/><circle cx="12" cy="12" r="2.2"/><path d="m7 11.2 3-1.1M14 11.4l3.2-4.6M14 12.8l3 4.6"/>',
    "pulse": '<path d="M2 12h4.2l2.4-6.5 5 13 2.4-6.5H22"/>',
    "waves": '<path d="M2.5 8.5c2.6-2.6 4.4-2.6 7 0s4.4 2.6 7 0 4.4-2.6 5-1.5"/><path d="M2.5 14c2.6-2.6 4.4-2.6 7 0s4.4 2.6 7 0 4.4-2.6 5-1.5"/>',
    "award": '<circle cx="12" cy="9" r="5.3"/><path d="m8.8 13.4-1.4 7.1 4.6-2.2 4.6 2.2-1.4-7.1"/><path d="m10.2 9 1.2 1.2 2.4-2.6"/>',
    "sparkles": '<path d="m12 3 1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"/><path d="m19 16 .7 2.3L22 19l-2.3.7L19 22l-.7-2.3L16 19l2.3-.7z"/>',
    "flask": '<path d="M9 3h6"/><path d="M10 3v6L4.8 18.5A2 2 0 0 0 6.6 21h10.8a2 2 0 0 0 1.8-2.5L14 9V3"/><path d="M7.5 15h9"/>',
    "folder": '<path d="M3 7a2 2 0 0 1 2-2h5l2 2h7a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
    "check": '<path d="m5 12 4.5 4.5L19 7"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "close": '<path d="m6 6 12 12M18 6 6 18"/>',
    "map-pin": '<path d="M12 21s7-5.3 7-11a7 7 0 1 0-14 0c0 5.7 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "file-text": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4"/><path d="M9 12h6M9 16h5"/>',
    "lock": '<rect x="5" y="10" width="14" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/><circle cx="12" cy="15" r="1" fill="currentColor" stroke="none"/>',
    "newspaper": '<path d="M5 4h12a1 1 0 0 1 1 1v15H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/><path d="M18 8h2a1 1 0 0 1 1 1v9a2 2 0 0 1-2 2h-1"/><path d="M7 8h7M7 11h7M7 14h4"/>',
    "wechat": '<path d="M9.3 4.6c-4 0-7.1 2.6-7.1 5.9 0 1.8 1 3.4 2.6 4.5L4 17.8l3-1.4c.7.2 1.5.3 2.3.3 4 0 7.1-2.6 7.1-5.9s-3.1-6.2-7.1-6.2z"/><path d="M15 9.7c3.7 0 6.7 2.4 6.7 5.4 0 1.6-.9 3-2.3 4l.6 2.4-2.6-1.2c-.7.2-1.6.4-2.4.4-3.7 0-6.7-2.3-6.7-5.3 0-.8.2-1.5.5-2.2"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.5 4 5.5 4 9s-1.4 6.5-4 9c-2.6-2.5-4-5.5-4-9s1.4-6.5 4-9z"/>',
    "zhihu": '<path d="M5 4.5h14a2 2 0 0 1 2 2v8.5a2 2 0 0 1-2 2h-6.5L8 20.5v-3.5H5a2 2 0 0 1-2-2V6.5a2 2 0 0 1 2-2z"/><path d="M8 9h8M8 12.5h5"/>',
}


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def nl2br(value: str) -> str:
    return esc(value).replace("\n", "<br>")


def lang_tag(obj: dict, tag: str = "span", cls: str = "", br: bool = False) -> str:
    inner = nl2br if br else esc
    prefix = f"{cls} " if cls else ""
    return (
        f'<{tag} class="{prefix}lang-zh" lang="zh-CN">{inner(obj["zh"])}</{tag}>'
        f'<{tag} class="{prefix}lang-en" lang="en">{inner(obj["en"])}</{tag}>'
    )


def lang_list(obj: dict[str, list[str]], cls: str) -> str:
    zh = "".join(f"<li>{esc(item)}</li>" for item in obj["zh"])
    en = "".join(f"<li>{esc(item)}</li>" for item in obj["en"])
    return (
        f'<ul class="{cls} lang-zh" lang="zh-CN">{zh}</ul>'
        f'<ul class="{cls} lang-en" lang="en">{en}</ul>'
    )


def link_label(label: object) -> str:
    if isinstance(label, dict):
        return lang_tag(label)
    return esc(label)


def lang_block_text(obj: dict[str, str], tag: str, cls: str) -> str:
    prefix = f"{cls} " if cls else ""
    return (
        f'<{tag} class="{prefix}lang-zh" lang="zh-CN">{esc(obj["zh"])}</{tag}>'
        f'<{tag} class="{prefix}lang-en" lang="en">{esc(obj["en"])}</{tag}>'
    )


def icon(name: str, cls: str = "icon") -> str:
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#icon-{name}"></use></svg>'


def aria_i18n(obj: dict[str, str]) -> str:
    return (
        f'aria-label="{esc(obj["zh"])}" data-aria-zh="{esc(obj["zh"])}" '
        f'data-aria-en="{esc(obj["en"])}"'
    )


def alt_i18n(obj: dict[str, str]) -> str:
    return (
        f'alt="{esc(obj["zh"])}" data-alt-zh="{esc(obj["zh"])}" '
        f'data-alt-en="{esc(obj["en"])}"'
    )


def new_tab_hint() -> str:
    return f'<span class="sr-only">{lang_tag(UI["newTab"])}</span>'


def external_attrs() -> str:
    return 'target="_blank" rel="noopener noreferrer"'


def icon_sprite() -> str:
    symbols = "".join(
        f'<symbol id="icon-{name}" viewBox="0 0 24 24">{paths}</symbol>'
        for name, paths in ICONS.items()
    )
    return f'<svg class="icon-sprite" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{symbols}</svg>'


def brand_mark() -> str:
    return (
        '<svg class="brand-svg" viewBox="0 0 40 40" aria-hidden="true" focusable="false">'
        '<circle cx="20" cy="20" r="12.5"/>'
        '<ellipse cx="20" cy="20" rx="18" ry="6.4" transform="rotate(-28 20 20)"/>'
        '<circle class="brand-core" cx="20" cy="20" r="2.7"/>'
        '<circle class="brand-sat" cx="34.6" cy="11.5" r="1.6"/>'
        '</svg>'
    )


def build_header() -> str:
    nav = "".join(
        f'<a href="#{item["id"]}" data-nav="{item["id"]}">{lang_tag(item)}</a>'
        for item in DATA["nav"]
    )
    brand_name = {"zh": "施昊哲", "en": "Haozhe Shi"}
    brand_sub = {"zh": "个人主页", "en": "Personal Homepage"}
    return f'''
<a class="skip-link" href="#main">{lang_tag(UI["skip"])}</a>
<header class="site-header" id="site-header">
  <div class="container header-inner">
    <a class="brand" href="#top">
      {brand_mark()}
      <span class="brand-text">
        <span class="brand-name">{lang_tag(brand_name)}</span>
        <span class="brand-sub">{lang_tag(brand_sub)}</span>
      </span>
    </a>
    <nav class="primary-nav" id="primary-nav" {aria_i18n(UI["navLabel"])}>
      {nav}
    </nav>
    <div class="header-actions">
      <div class="lang-toggle" role="group" {aria_i18n(UI["languageGroup"])}>
        <button type="button" data-set-lang="en" aria-label="English" aria-pressed="true">EN</button>
        <button type="button" data-set-lang="zh" aria-label="中文" aria-pressed="false">中</button>
      </div>
      <button class="menu-toggle" type="button" aria-controls="primary-nav" aria-expanded="false" {aria_i18n(UI["menuLabel"])}>
        <span class="menu-icon menu-open">{icon("menu")}</span>
        <span class="menu-icon menu-close">{icon("close")}</span>
      </button>
    </div>
  </div>
</header>'''


def orbit_art() -> str:
    return '''
<svg class="orbits" viewBox="0 0 440 400" aria-hidden="true" focusable="false">
  <g class="orbit-group orbit-slow">
    <circle cx="220" cy="200" r="178"/>
    <ellipse cx="220" cy="200" rx="206" ry="86" transform="rotate(-24 220 200)"/>
    <ellipse class="orbit-dash" cx="220" cy="200" rx="190" ry="118" transform="rotate(54 220 200)"/>
    <ellipse class="orbit-accent" cx="220" cy="200" rx="150" ry="194" transform="rotate(14 220 200)"/>
    <circle class="orbit-dot" cx="405" cy="190" r="4.2"/>
    <circle class="orbit-dot orbit-dot-teal" cx="92" cy="322" r="3.3"/>
    <circle class="orbit-dot orbit-dot-hollow" cx="322" cy="50" r="4.5"/>
  </g>
  <g class="orbit-group orbit-reverse">
    <circle class="orbit-dash" cx="220" cy="200" r="128"/>
    <circle class="orbit-dot orbit-dot-teal" cx="348" cy="200" r="3"/>
  </g>
  <g class="orbit-cross" aria-hidden="true">
    <path d="M220 12v18M220 370v18M32 200h18M390 200h18"/>
  </g>
</svg>'''


def build_hero() -> str:
    hero = DATA["hero"]
    fig = hero["figure"]
    angles = ["225deg", "315deg", "45deg", "135deg"]
    chips = "".join(
        f'<div class="electron" style="--angle: {angles[i]}"><div class="electron-spin">'
        f'<span class="figure-chip"><span class="chip-dot" aria-hidden="true"></span>'
        f'{lang_tag({"zh": fig["chips"]["zh"][i], "en": fig["chips"]["en"][i]})}</span>'
        f'</div></div>'
        for i in range(len(angles))
    )
    github_link = f'<a class="text-link" href="https://github.com/de-Sitter" {external_attrs()}>{icon("code")}<span>GitHub</span>{new_tab_hint()}</a>'
    orcid_link = f'<a class="text-link" href="https://orcid.org/0009-0004-8513-8910" {external_attrs()}>{icon("id-card")}<span>ORCID</span>{new_tab_hint()}</a>'
    zhihu_link = f'<a class="text-link" href="https://www.zhihu.com/people/3-94-22-82" {external_attrs()}>{icon("zhihu")}<span>{lang_tag({"zh": "知乎", "en": "Zhihu"})}</span>{new_tab_hint()}</a>'
    return f'''
<section class="hero" id="hero" aria-labelledby="hero-title">
  <div class="container hero-grid">
    <div class="hero-copy">
      <p class="eyebrow"><span class="eyebrow-dot" aria-hidden="true"></span>{lang_tag(hero["eyebrow"])}</p>
      <h1 class="hero-title" id="hero-title">
        <span class="hero-name lang-zh" lang="zh-CN">施昊哲</span>
        <span class="hero-name lang-en" lang="en">Haozhe Shi</span>
      </h1>
      <p class="hero-latin">{lang_tag(hero["latin"])}</p>
      <p class="hero-role">{lang_tag(hero["role"])}</p>
      <p class="hero-lead">{lang_tag(hero["lead"])}</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="#research">{lang_tag(hero["primaryCta"])}{icon("arrow-down")}</a>
        <a class="btn btn-ghost" href="mailto:{esc(DATA["contact"]["email"])}">{icon("mail")}{lang_tag(hero["secondaryCta"])}</a>
      </div>
      <div class="hero-socials">
        {github_link}
        {orcid_link}
        {zhihu_link}
      </div>
    </div>
    <div class="hero-figure">
      <figure class="figure-card">
        <div class="figure-top"><span>{esc(fig["topLeft"])}</span><span>{esc(fig["topRight"])}</span></div>
        <div class="figure-stage">
          <div class="orbit-stage">
            {orbit_art()}
            <div class="avatar-ring">
              <img src="assets/img/avatar.jpg" width="460" height="460" {alt_i18n(fig["alt"])} loading="eager" decoding="async" fetchpriority="high">
            </div>
          </div>
          <div class="electron-layer">{chips}</div>
        </div>
        <div class="figure-bottom"><span>{esc(fig["bottomLeft"])}</span><span>{esc(fig["bottomRight"])}</span></div>
      </figure>
    </div>
  </div>
  <div class="container facts-wrap">
    <dl class="facts">
      {"".join(build_fact(f) for f in DATA["facts"])}
    </dl>
  </div>
</section>'''


def build_fact(fact: dict) -> str:
    return f'''
<div class="fact">
  <dt>
    <span class="fact-icon">{icon(fact["icon"])}</span>
    <span class="fact-label">{lang_tag(fact["label"])}</span>
  </dt>
  <dd>{lang_tag(fact["value"], br=True)}</dd>
</div>'''


def section_head(section: dict, title_id: str) -> str:
    return f'''
<header class="section-head">
  <p class="section-index">
    <span class="section-num">{esc(section["index"])}</span>
    <span class="section-rule" aria-hidden="true"></span>
    <span class="section-label">{lang_tag(section["label"])}</span>
  </p>
  <div class="section-heading">
    <h2 id="{title_id}">{lang_tag(section["heading"], br=True)}</h2>
    <p class="section-lead">{lang_tag(section["lead"])}</p>
  </div>
</header>'''


def build_research() -> str:
    sec = DATA["research"]
    cards = []
    for card in sec["cards"]:
        cards.append(f'''
<article class="research-card">
  <div class="research-top">
    <span class="research-no">{esc(card["no"])}</span>
    <span class="icon-tile">{icon(card["icon"])}</span>
  </div>
  <h3>{lang_tag(card["title"])}</h3>
  <p>{lang_tag(card["desc"])}</p>
  {lang_list(card["tags"], "keywords")}
</article>''')
    vision = sec["vision"]
    return f'''
<section class="section section-research" id="research" aria-labelledby="research-title">
  <div class="container">
    {section_head(sec, "research-title")}
    <div class="research-grid">
      {"".join(cards)}
    </div>
    <div class="vision">
      <p class="vision-kicker">{lang_tag(vision["kicker"])}</p>
      <p class="vision-text">{lang_tag(vision["text"])}</p>
    </div>
  </div>
</section>'''


def build_authors(authors: list[dict]) -> str:
    parts = []
    for author in authors:
        cls = ' class="self"' if author.get("self") else ""
        parts.append(f'<span{cls}>{esc(author["name"])}</span>')
    return ", ".join(parts)


def build_publications() -> str:
    sec = DATA["publications"]
    entries = []
    for pub in sec["items"]:
        first_href = pub["links"][0]["href"] if pub.get("links") else ""
        if first_href:
            title = f'<a href="{esc(first_href)}" {external_attrs()}>{esc(pub["title"])}{new_tab_hint()}</a>'
        else:
            title = esc(pub["title"])
        links = "".join(
            f'<a class="pub-link" href="{esc(link["href"])}" {external_attrs()}>{icon(link["icon"])}<span>{esc(link["label"])}</span>{new_tab_hint()}</a>'
            for link in pub["links"]
        )
        entries.append(f'''
<article class="pub">
  <div class="pub-meta">
    <span class="pub-year">{esc(pub["year"])}</span>
    <span class="pub-kind">{lang_tag(pub["kind"])}</span>
  </div>
  <div class="pub-body">
    <div class="pub-badges">
      <span class="badge badge-venue">{icon("file-text")}{esc(pub["venue"])}</span>
    </div>
    <h3 class="pub-title">{title}</h3>
    <p class="pub-authors">{build_authors(pub["authors"])}</p>
    <p class="pub-summary">{lang_tag(pub["summary"])}</p>
    <div class="pub-foot">
      {lang_list(pub["topics"], "pub-topics")}
      <div class="pub-links">{links}</div>
    </div>
  </div>
</article>''')
    return f'''
<section class="section section-publications" id="publications" aria-labelledby="publications-title">
  <div class="container">
    {section_head(sec, "publications-title")}
    <div class="pub-list">
      {"".join(entries)}
    </div>
  </div>
</section>'''


def vortex_art() -> str:
    return '''
<svg class="vortex-svg" viewBox="0 0 260 260" aria-hidden="true" focusable="false">
  <g class="vortex-rotor">
    <circle class="v-ring" cx="130" cy="130" r="98"/>
    <circle class="v-ring v-dash" cx="130" cy="130" r="74"/>
    <circle class="v-ring" cx="130" cy="130" r="48"/>
    <path class="v-wave" d="M130 130C130 92 175 78 195 101c25 30 1 75-40 83-47 9-87-24-85-66 2-42 42-70 81-62"/>
    <path class="v-wave v-wave-2" d="M130 130c0 18-30 30-46 12-19-22-6-54 23-64"/>
    <circle class="v-core" cx="130" cy="130" r="5.5"/>
    <circle class="v-sat" cx="219" cy="92" r="3"/>
    <circle class="v-sat v-sat-teal" cx="61" cy="184" r="2.5"/>
  </g>
  <path class="v-axis" d="M18 130h18M224 130h18M130 18v18M130 224v18"/>
</svg>'''


def project_links(links: list[dict]) -> str:
    return "".join(
        f'<a class="project-link" href="{esc(link["href"])}" {external_attrs()}>{icon(link["icon"])}<span>{esc(link["label"])}</span>{new_tab_hint()}</a>'
        for link in links
    )


def build_projects() -> str:
    sec = DATA["projects"]
    cards = []
    for project in sec["items"]:
        featured = bool(project.get("featured"))
        kicker_label = UI["featuredProject"] if featured else UI["repository"]
        kicker = (
            f'<p class="project-kicker">{icon("folder")}'
            f'<span>{esc(project["no"])} / {lang_tag(kicker_label)}</span></p>'
        )
        status = ""
        if project.get("status"):
            status = f'<span class="project-status">{icon("lock")}{lang_tag(UI["codeNotPublic"])}</span>'
        tags = lang_list(project["tags"], "project-tags")
        desc = f'<p class="project-desc">{lang_tag(project["desc"])}</p>'
        foot = (
            f'<div class="project-foot"><span class="repo-meta">{esc(project["meta"])}</span>'
            f'<div class="project-links">{project_links(project["links"])}</div></div>'
        )
        if featured:
            highlights = lang_list(project["highlights"], "project-highlights")
            cards.append(f'''
<article class="project project-featured">
  <div class="project-main">
    {kicker}
    <h3 class="project-title">{esc(project["title"])}</h3>
    {desc}
    {tags}
    {foot}
  </div>
  <div class="project-side">
    <div class="vortex-wrap">{vortex_art()}</div>
    {highlights}
  </div>
</article>''')
        else:
            head = (
                f'<div class="project-head"><h3 class="project-title">{esc(project["title"])}</h3>'
                f'{status}</div>'
            )
            cards.append(f'''
<article class="project">
  {kicker}
  {head}
  {desc}
  {tags}
  {foot}
</article>''')
    return f'''
<section class="section section-projects" id="projects" aria-labelledby="projects-title">
  <div class="container">
    {section_head(sec, "projects-title")}
    <div class="projects-grid">
      {"".join(cards)}
    </div>
  </div>
</section>'''


def build_honors() -> str:
    sec = DATA["honors"]
    groups = []
    for group in sec["groups"]:
        items = "".join(
            f'<li class="honor-item"><span class="honor-year">{esc(item["year"])}</span>'
            f'<span class="honor-text">{lang_tag({"zh": item["zh"], "en": item["en"]})}</span></li>'
            for item in group["items"]
        )
        groups.append(f'''
<article class="honor-group">
  <header class="honor-head">
    <span class="icon-tile">{icon(group["icon"])}</span>
    <h3>{lang_tag(group["title"])}</h3>
    <span class="honor-count" aria-hidden="true">{len(group["items"]):02d}</span>
  </header>
  <ul class="honor-list">{items}</ul>
</article>''')
    return f'''
<section class="section section-honors" id="honors" aria-labelledby="honors-title">
  <div class="container">
    {section_head(sec, "honors-title")}
    <div class="honors-grid">
      {"".join(groups)}
    </div>
  </div>
</section>'''


def build_press() -> str:
    sec = DATA["press"]
    cards = []
    for item in sec["items"]:
        cards.append(f'''
<article class="press-card">
  <div class="press-top">
    <span class="press-icon">{icon(item["icon"])}</span>
    <div class="press-meta">
      <span class="press-source">{lang_tag(item["source"])}</span>
      <span class="press-kind">{lang_tag(item["kind"])}</span>
    </div>
    <span class="press-date">{esc(item["date"])}</span>
  </div>
  <h3 class="press-title">{lang_tag(item["title"])}</h3>
  <p class="press-summary">{lang_tag(item["summary"])}</p>
  <div class="press-foot">
    <a class="pub-link" href="{esc(item["href"])}" {external_attrs()}>{icon("arrow-up-right")}<span>{lang_tag(UI["readCoverage"])}</span>{new_tab_hint()}</a>
  </div>
</article>''')
    return f'''
<section class="section section-press" id="press" aria-labelledby="press-title">
  <div class="container">
    {section_head(sec, "press-title")}
    <div class="press-grid">
      {"".join(cards)}
    </div>
  </div>
</section>'''


def build_contact() -> str:
    sec = DATA["contact"]
    links = "".join(
        f'<a class="contact-link" href="{esc(link["href"])}" {external_attrs()}>{icon(link["icon"])}<span>{link_label(link["label"])}</span>{new_tab_hint()}</a>'
        for link in sec["links"]
    )
    return f'''
<section class="section section-contact" id="contact" aria-labelledby="contact-title">
  <div class="container">
    <div class="contact-card">
      <div class="contact-main">
        <p class="contact-kicker">{esc(sec["index"])} <span class="contact-slash">/</span> {lang_tag(sec["kicker"])}</p>
        <h2 id="contact-title">{lang_tag(sec["heading"])}</h2>
        <p class="contact-text">{lang_tag(sec["text"])}</p>
      </div>
      <div class="contact-side">
        <a class="contact-email" href="mailto:{esc(sec["email"])}">{icon("mail")}<span>{esc(sec["email"])}</span></a>
        <div class="contact-links">{links}</div>
        <p class="contact-place">{icon("map-pin")}{lang_tag(sec["place"])}</p>
      </div>
    </div>
  </div>
</section>'''


def build_footer() -> str:
    name = {"zh": "施昊哲", "en": "Haozhe Shi"}
    return f'''
<footer class="site-footer">
  <div class="container footer-inner">
    <p class="footer-copy"><span>© 2026</span> {lang_tag(name)} <span class="footer-sep" aria-hidden="true">·</span> <span>Physics × AI</span></p>
    <a class="footer-top" href="#top">{lang_tag(UI["backToTop"])}{icon("arrow-up")}</a>
  </div>
</footer>'''


def person_jsonld() -> str:
    meta = DATA["meta"]
    person = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": "Haozhe Shi",
        "alternateName": "施昊哲",
        "url": meta["siteUrl"],
        "image": meta["siteUrl"] + "assets/img/avatar.jpg",
        "description": meta["description"]["en"],
        "jobTitle": "Ph.D. Student in Physics",
        "affiliation": {"@type": "CollegeOrUniversity", "name": "Fudan University"},
        "alumniOf": {"@type": "CollegeOrUniversity", "name": "Fudan University"},
        "email": "mailto:" + DATA["contact"]["email"],
        "sameAs": [link["href"] for link in DATA["contact"]["links"]],
        "knowsAbout": [
            "Theoretical physics",
            "Computational physics",
            "Electronic structure",
            "Graph neural networks",
            "Superconductivity",
            "Open quantum systems",
            "AI for Science",
        ],
    }
    payload = json.dumps(person, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'<script type="application/ld+json">{payload}</script>'


def build_page() -> str:
    meta = DATA["meta"]
    meta_js = {
        "zh": {"title": meta["title"]["zh"], "description": meta["description"]["zh"]},
        "en": {"title": meta["title"]["en"], "description": meta["description"]["en"]},
    }
    meta_json = json.dumps(meta_js, ensure_ascii=False).replace("</", "<\\/")
    early_lang = (
        "<script>(function(){try{var p=new URLSearchParams(location.search).get('lang'),"
        "s=localStorage.getItem('site-language'),l=(p==='en'||p==='zh')?p:"
        "(s==='en'||s==='zh')?s:'en';if(l==='zh'){document.documentElement.dataset.lang='zh';"
        "document.documentElement.lang='zh-CN';}}catch(e){}})();</script>"
    )
    page = f'''<!DOCTYPE html>
<html lang="en" data-lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  {early_lang}
  <title>{esc(meta["title"]["en"])}</title>
  <meta name="description" content="{esc(meta["description"]["en"])}" id="meta-description">
  <meta name="author" content="Haozhe Shi">
  <meta name="theme-color" content="#f4f1e8">
  <meta name="color-scheme" content="light">
  <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
  <link rel="canonical" href="{esc(meta["siteUrl"])}">
  <meta name="robots" content="index, follow">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Haozhe Shi">
  <meta property="og:url" content="{esc(meta["siteUrl"])}">
  <meta property="og:title" content="{esc(meta["ogTitle"])}" id="og-title">
  <meta property="og:description" content="{esc(meta["ogDescription"])}" id="og-description">
  <meta property="og:image" content="{esc(meta["siteUrl"])}assets/img/og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:locale" content="en_US" id="og-locale">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(meta["ogTitle"])}">
  <meta name="twitter:description" content="{esc(meta["ogDescription"])}">
  <meta name="twitter:image" content="{esc(meta["siteUrl"])}assets/img/og-image.png">
  {person_jsonld()}
  <link rel="preload" href="assets/fonts/newsreader-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="assets/fonts/manrope-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="assets/css/style.css">
  <script type="application/json" id="site-meta">{meta_json}</script>
</head>
<body id="top">
  {icon_sprite()}
  {build_header()}
  <main id="main">
    {build_hero()}
    {build_research()}
    {build_publications()}
    {build_projects()}
    {build_honors()}
    {build_press()}
    {build_contact()}
  </main>
  {build_footer()}
  <script src="assets/js/main.js" defer></script>
</body>
</html>
'''
    return re.sub(r"(?m)^[ \t]+$", "", page)


def main() -> None:
    page = build_page()
    (ROOT / "index.html").write_text(page, encoding="utf-8", newline="\n")
    meta = DATA["meta"]
    site_url = meta["siteUrl"]
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\nSitemap: " + site_url + "sitemap.xml\n",
        encoding="utf-8",
        newline="\n",
    )
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        "  <url>\n"
        f"    <loc>{esc(site_url)}</loc>\n"
        f"    <lastmod>{esc(meta['lastModified'])}</lastmod>\n"
        "  </url>\n"
        "</urlset>\n",
        encoding="utf-8",
        newline="\n",
    )
    print(f"Built index.html ({len(page.encode('utf-8')):,} bytes)")


if __name__ == "__main__":
    main()
