#!/usr/bin/env python3
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from html import escape
import re

ROOT = Path(__file__).resolve().parent
SITE_URL = "https://zachisntdead.com"
DEFAULT_IMAGE = f"{SITE_URL}/assets/ZID.png"
# Top-level pages listed in sitemap.xml alongside the generated posts.
STATIC_PAGES = ["", "about.html", "build-log.html", "synesthesia-log.html"]
MARKDOWN_DIR = ROOT / "markdown"
OUTPUT_DIR = ROOT / "posts"

SINGLE_TEMPLATE = (ROOT / "posts" / "art" / "_single-template.html").read_text()
GALLERY_TEMPLATE = (ROOT / "posts" / "art" / "_gallery-template.html").read_text()
GENERIC_TEMPLATE = (ROOT / "posts" / "_md-template.html").read_text()

IMAGE_RE = re.compile(r"^!\[(.*?)\]\((.*?)\)\s*$")
INLINE_CODE_RE = re.compile(r"`([^`]+)`")
ORDERED_LIST_RE = re.compile(r"^\s*\d+\.\s+(.*)$")
UNORDERED_LIST_RE = re.compile(r"^\s*[-*]\s+(.*)$")


@dataclass
class FrontMatter:
    title: str
    date: str
    section: str
    type: str
    label: str
    summary: str
    post_to_site: bool
    source: Path


def parse_front_matter(lines: list[str], source: Path) -> FrontMatter:
    data: dict[str, str] = {}
    for line in lines:
        if not line.strip() or ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip().lower()] = value.strip()

    return FrontMatter(
        title=data.get("title", "Untitled"),
        date=data.get("date", "YYYY-MM-DD"),
        section=data.get("section", "art"),
        type=data.get("type", "single"),
        label=data.get("label", ""),
        summary=data.get("summary", ""),
        post_to_site=data.get("post-to-site", "false").lower() in {"true", "yes", "1"},
        source=source,
    )


def slugify(title: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", title.strip().lower())
    return slug.strip("-") or "post"


def extract_summary(lines: list[str]) -> str:
    for raw in lines:
        line = raw.strip()
        if not line or line.startswith("#") or IMAGE_RE.match(line):
            continue
        return line
    return "New post."


def normalize_image_path(path: str) -> str:
    if path.startswith("http://") or path.startswith("https://"):
        return path
    if path.startswith("/") or path.startswith("../"):
        return path
    if path.startswith("assets/optimized/"):
        return path
    if path.startswith("assets/"):
        return f"{path.replace('assets/', 'assets/optimized/', 1)}"
    return f"../../assets/optimized/{path}"


def thumb_for(path: str) -> str:
    if path.startswith("http://") or path.startswith("https://"):
        return path
    if path.endswith("-thumb.png") or path.endswith("-thumb.jpg") or path.endswith("-thumb.jpeg"):
        return path
    if "." not in path:
        return path
    base, ext = path.rsplit(".", 1)
    return f"{base}-thumb.{ext}"


def split_gallery_and_body(lines: list[str], use_gallery: bool) -> tuple[list[tuple[str, str]], list[str]]:
    if not use_gallery:
        return [], lines

    cleaned = list(lines)
    index = 0
    # Skip leading blank lines
    while index < len(cleaned) and not cleaned[index].strip():
        index += 1
    # Skip a single leading H1
    if index < len(cleaned) and cleaned[index].strip().startswith("# "):
        index += 1
    # Skip blank lines after H1
    while index < len(cleaned) and not cleaned[index].strip():
        index += 1

    gallery_images: list[tuple[str, str]] = []
    block_start = index
    while index < len(cleaned):
        match = IMAGE_RE.match(cleaned[index].strip())
        if not match:
            break
        alt, path = match.groups()
        gallery_images.append((alt, path))
        index += 1
    if not gallery_images:
        return [], lines

    body = cleaned[:block_start] + cleaned[index:]
    return gallery_images, body


BOLD_RE = re.compile(r"\*\*([^*]+)\*\*")
ITALIC_RE = re.compile(r"(?<!\*)\*([^*]+)\*(?!\*)")
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def format_inline(text: str) -> str:
    """Very small markdown-ish inline formatter.

    Order matters: code first, then links/emphasis.
    """

    def repl_code(m: re.Match[str]) -> str:
        return f"<code>{m.group(1)}</code>"

    text = INLINE_CODE_RE.sub(repl_code, text)

    def repl_link(m: re.Match[str]) -> str:
        label, href = m.group(1), m.group(2)
        return f'<a href="{href}">{label}</a>'

    text = LINK_RE.sub(repl_link, text)
    text = BOLD_RE.sub(r"<strong>\1</strong>", text)
    text = ITALIC_RE.sub(r"<em>\1</em>", text)
    return text


def markdown_to_html(lines: list[str]) -> str:
    html: list[str] = []
    image_run: list[tuple[str, str]] = []
    in_code_block = False
    list_mode: str | None = None
    paragraph: list[str] = []

    def flush_paragraph() -> None:
        nonlocal paragraph
        if not paragraph:
            return
        # Join wrapped lines into a single paragraph; keep intentional <br> where author used two spaces.
        parts: list[str] = []
        for chunk in paragraph:
            if chunk.endswith("  "):
                parts.append(format_inline(chunk.rstrip()))
                parts.append("<br />")
            else:
                parts.append(format_inline(chunk.strip()))
        text = " ".join([p for p in parts if p]).replace(" <br /> ", "<br />")
        html.append(f"<p>{text}</p>")
        paragraph = []

    def flush_images() -> None:
        nonlocal image_run
        if not image_run:
            return
        flush_paragraph()
        if len(image_run) >= 2:
            html.append('<div class="inline-gallery">')
            for alt, path in image_run:
                src = normalize_image_path(path)
                html.append(f'  <img class="inline-image" src="{src}" alt="{alt}" />')
            html.append("</div>")
        else:
            alt, path = image_run[0]
            src = normalize_image_path(path)
            html.append(f'<img class="inline-image" src="{src}" alt="{alt}" />')
        image_run = []

    def close_list() -> None:
        nonlocal list_mode
        if list_mode == "ol":
            html.append("</ol>")
        elif list_mode == "ul":
            html.append("</ul>")
        list_mode = None

    for raw in lines:
        line = raw.rstrip("\n")
        stripped = line.strip()

        if stripped.startswith("```"):
            flush_images()
            flush_paragraph()
            close_list()
            if not in_code_block:
                html.append("<pre><code>")
                in_code_block = True
            else:
                html.append("</code></pre>")
                in_code_block = False
            continue

        if in_code_block:
            html.append(line)
            continue

        if not stripped:
            flush_images()
            flush_paragraph()
            close_list()
            html.append("")
            continue

        image_match = IMAGE_RE.match(stripped)
        if image_match:
            image_run.append(image_match.groups())
            continue

        flush_images()

        ordered_match = ORDERED_LIST_RE.match(stripped)
        unordered_match = UNORDERED_LIST_RE.match(stripped)
        if ordered_match or unordered_match:
            flush_paragraph()
            desired_mode = "ol" if ordered_match else "ul"
            if list_mode != desired_mode:
                close_list()
                html.append(f"<{desired_mode}>")
                list_mode = desired_mode
            item_text = ordered_match.group(1) if ordered_match else unordered_match.group(1)
            html.append(f"  <li>{format_inline(item_text.strip())}</li>")
            continue
        else:
            close_list()

        if stripped.startswith("## "):
            flush_paragraph()
            html.append(f"<h2>{format_inline(stripped[3:].strip())}</h2>")
            continue
        if stripped.startswith("# "):
            flush_paragraph()
            html.append(f"<h1>{format_inline(stripped[2:].strip())}</h1>")
            continue

        # Allow raw HTML blocks (for embeds) to pass through.
        if stripped.startswith("<") and stripped.endswith(">"):
            flush_paragraph()
            html.append(line)
            continue

        paragraph.append(line)

    flush_images()
    flush_paragraph()
    close_list()

    return "\n".join(html)


def build_gallery_html(fm: FrontMatter, images: list[tuple[str, str]]) -> str:
    if not images:
        raise SystemExit(f"Gallery type requires images in {fm.source}")

    html = GALLERY_TEMPLATE
    section_label = fm.section.replace("-", " ").title()

    html = html.replace("Art Series Title · Zach Isn't Dead", f"{fm.title} · Zach Isn't Dead")
    html = html.replace("Art Series Title", fm.title)
    html = html.replace("YYYY-MM-DD · Art", f"{fm.date} · {section_label}")

    main_alt, main_path = images[0]
    main_src = normalize_image_path(main_path)
    main_block = f'<img src="{main_src}" alt="{main_alt}" />'
    html = re.sub(
        r"<div class=\"gallery-main\">[\s\S]*?</div>",
        f"<div class=\"gallery-main\">\n            {main_block}\n          </div>",
        html,
    )

    thumbs = []
    for idx, (alt, path) in enumerate(images, start=1):
        full_src = normalize_image_path(path)
        thumb_src = normalize_image_path(thumb_for(path))
        thumbs.append(
            f'            <button class="gallery-thumb" type="button" data-full="{full_src}" '
            f'data-alt="{alt or f"Image {idx}"}" data-caption="">\n'
            f'              <img src="{thumb_src}" alt="Thumbnail {idx}." />\n'
            f'            </button>'
        )
    thumbs_html = "\n".join(thumbs)
    html = re.sub(
        r"<div class=\"gallery-thumbs\">[\s\S]*?</div>",
        f"<div class=\"gallery-thumbs\">\n{thumbs_html}\n          </div>",
        html,
    )

    return html


def build_single_html(fm: FrontMatter, images: list[tuple[str, str]]) -> str:
    section_label = fm.section.replace("-", " ").title()

    # For non-art sections, and text-only art posts, use a simpler template with no required hero/media.
    if fm.section != "art" or fm.type == "text":
        html = GENERIC_TEMPLATE
        html = html.replace("Post Title · Zach Isn't Dead", f"{fm.title} · Zach Isn't Dead")
        html = html.replace("Post Title", fm.title)
        html = html.replace("YYYY-MM-DD · Category", f"{fm.date} · {section_label}")
        return html

    html = SINGLE_TEMPLATE
    html = html.replace("Art Title · Zach Isn't Dead", f"{fm.title} · Zach Isn't Dead")
    html = html.replace("Art Title", fm.title)
    html = html.replace("YYYY-MM-DD · Art", f"{fm.date} · {section_label}")

    image_path = images[0][1] if images else "your-image.jpg"
    html = html.replace("../../assets/your-image.jpg", normalize_image_path(image_path))
    return html


def head_meta(fm: FrontMatter, url: str, description: str, image: str | None) -> str:
    """SEO tags for a post page: description, canonical, Open Graph and Twitter."""
    title = escape(f"{fm.title} · Zach Isn't Dead", quote=True)
    desc = escape(description, quote=True)
    img = image or DEFAULT_IMAGE
    lines = [
        f'  <meta name="description" content="{desc}">',
        f'  <link rel="canonical" href="{url}">',
        f'  <meta property="og:type" content="article">',
        f'  <meta property="og:site_name" content="Zach Isn\'t Dead">',
        f'  <meta property="og:title" content="{title}">',
        f'  <meta property="og:description" content="{desc}">',
        f'  <meta property="og:url" content="{url}">',
        f'  <meta property="og:image" content="{img}">',
        f'  <meta name="twitter:card" content="summary_large_image">',
        f'  <meta name="twitter:image" content="{img}">',
        f'  <meta name="author" content="Zach Gastley">',
    ]
    if fm.date:
        lines.append(f'  <meta property="article:published_time" content="{fm.date}">')
    if not fm.post_to_site:
        # Drafts and examples still get built, but search engines should skip them.
        lines.append('  <meta name="robots" content="noindex">')
    return "\n".join(lines)


def absolute_image(path: str) -> str | None:
    if not path or path.startswith("your-image"):
        return None
    if path.startswith("http"):
        return path
    return f"{SITE_URL}/" + normalize_image_path(path).lstrip("./").replace("../", "")


def write_sitemap(entries: list[tuple[FrontMatter, Path, str]]) -> None:
    urls: list[tuple[str, str | None]] = [(f"{SITE_URL}/{page}", None) for page in STATIC_PAGES]
    for fm, out_file, _summary in sorted(entries, key=lambda e: (e[0].section, e[0].date)):
        if not fm.post_to_site:
            continue
        urls.append((f"{SITE_URL}/posts/{fm.section}/{out_file.name}", fm.date or None))
    body = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, lastmod in urls:
        body.append("  <url>")
        body.append(f"    <loc>{loc}</loc>")
        if lastmod:
            body.append(f"    <lastmod>{lastmod}</lastmod>")
        body.append("  </url>")
    body.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(body) + "\n")
    print(f"Wrote {ROOT / 'sitemap.xml'} ({len(urls)} URLs)")


def standalone_page(section: str) -> bool:
    """A section whose sections/<name>.html is a full page gets its own URL."""
    section_file = ROOT / "sections" / f"{section}.html"
    return section_file.exists() and section_file.read_text().lstrip().lower().startswith("<!doctype")


def log_nav(prev_post: tuple[str, str] | None, next_post: tuple[str, str] | None) -> str:
    parts = ['        <nav class="log-nav">']
    if prev_post:
        parts.append(f'          <a class="log-nav-prev" href="{prev_post[1]}">← Older: {prev_post[0]}</a>')
    if next_post:
        parts.append(f'          <a class="log-nav-next" href="{next_post[1]}">Newer: {next_post[0]} →</a>')
    parts.append("        </nav>")
    return "\n".join(parts)


def build_post(
    fm: FrontMatter,
    lines: list[str],
    prev_post: tuple[str, str] | None = None,
    next_post: tuple[str, str] | None = None,
) -> Path:
    gallery_images, body_lines = split_gallery_and_body(lines, fm.type == "gallery")
    content_html = markdown_to_html(body_lines)

    if fm.type == "gallery":
        html = build_gallery_html(fm, gallery_images)
    else:
        html = build_single_html(fm, gallery_images)

    section_label = fm.section.replace("-", " ").title()

    if standalone_page(fm.section):
        back_href = f"../../{fm.section}.html"
        footer = log_nav(prev_post, next_post) + "\n"
    else:
        back_href = f"../../index.html#{fm.section}"
        footer = ""

    html = re.sub(
        r"<section class=\"article\">[\s\S]*?</section>",
        lambda _m: f"<section class=\"article\">\n{content_html}\n{footer}        <a class=\"back-link\" href=\"{back_href}\">← Back to {section_label}</a>\n      </section>",
        html,
        count=1,
    )

    out_dir = OUTPUT_DIR / fm.section
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"{slugify(fm.title)}.html"

    url = f"{SITE_URL}/posts/{fm.section}/{out_file.name}"
    description = re.sub(r"<[^>]+>", "", fm.summary or extract_summary(body_lines)).strip()[:300]
    image = absolute_image(gallery_images[0][1]) if gallery_images else None
    if image is None:
        poster = re.search(r'poster="([^"]+)"', content_html)
        image = absolute_image(poster.group(1)) if poster else None
    html = re.sub(r"(</title>)", lambda m: m.group(1) + "\n" + head_meta(fm, url, description, image), html, count=1)
    out_file.write_text(html)
    print(f"Wrote {out_file}")
    return out_file


def rebuild_section_lists(entries: list[tuple[FrontMatter, Path, str]]) -> None:
    by_section: dict[str, list[tuple[FrontMatter, Path, str]]] = {}
    for fm, out_file, summary in entries:
        if not fm.post_to_site:
            continue
        by_section.setdefault(fm.section, []).append((fm, out_file, summary))

    for section, items in by_section.items():
        section_file = ROOT / "sections" / f"{section}.html"
        if not section_file.exists():
            continue
        html = section_file.read_text()
        if "<!-- md-posts:start -->" not in html or "<!-- md-posts:end -->" not in html:
            continue

        items.sort(key=lambda entry: entry[0].date, reverse=True)
        generated = []
        for fm, out_file, summary in items:
            href = f"posts/{fm.section}/{out_file.name}"
            meta = fm.label or fm.type.title()
            if standalone_page(section):
                meta = f"<time datetime=\"{fm.date}\">{fm.date}</time>"
            generated.append(
                "\n".join([
                    "    <article class=\"post-item\" data-origin=\"md\">",
                    f"      <div class=\"post-meta\">{meta}</div>",
                    f"      <h3><a class=\"content-link\" href=\"{href}\">{fm.title}</a></h3>",
                    f"      <p>{summary}</p>",
                    "    </article>",
                ])
            )

        generated_block = "\n".join(generated)
        html = re.sub(
            r"<!-- md-posts:start -->[\s\S]*?<!-- md-posts:end -->",
            f"<!-- md-posts:start -->\n{generated_block}\n    <!-- md-posts:end -->",
            html,
            count=1,
        )
        section_file.write_text(html)


def main() -> None:
    if not MARKDOWN_DIR.exists():
        print("No markdown directory found.")
        return

    parsed: list[tuple[FrontMatter, list[str]]] = []
    for md_path in sorted(MARKDOWN_DIR.glob("*.md")):
        lines = md_path.read_text().split("\n")
        try:
            blank_index = lines.index("")
        except ValueError:
            raise SystemExit(f"Missing blank line after front matter in {md_path}")

        fm = parse_front_matter(lines[:blank_index], md_path)
        parsed.append((fm, lines[blank_index + 1 :]))

    # Older/newer links between posts of a section that has its own page.
    neighbours: dict[Path, tuple[tuple[str, str] | None, tuple[str, str] | None]] = {}
    for section in {fm.section for fm, _ in parsed}:
        if not standalone_page(section):
            continue
        posts = sorted((fm for fm, _ in parsed if fm.section == section and fm.post_to_site), key=lambda f: f.date)
        links = [(f.title, f"{slugify(f.title)}.html") for f in posts]
        for i, f in enumerate(posts):
            neighbours[f.source] = (links[i - 1] if i > 0 else None, links[i + 1] if i + 1 < len(links) else None)

    entries: list[tuple[FrontMatter, Path, str]] = []
    for fm, body_lines in parsed:
        prev_post, next_post = neighbours.get(fm.source, (None, None))
        out_file = build_post(fm, body_lines, prev_post, next_post)
        summary = fm.summary or extract_summary(body_lines)
        entries.append((fm, out_file, summary))

    rebuild_section_lists(entries)
    write_sitemap(entries)


if __name__ == "__main__":
    main()
