title: Field Notes: Weekly Watch Posts
date: 2026-02-20
section: field-notes
type: single
label: Field Notes
summary: Weekly log of the site polish and Instagram tooling that took shape over the last few days.
post-to-site: true

Another week, another patch of light through the workshop. I keep writing these notes because they help the usual chaos of digging into code, cron jobs, and art feel like part of a story instead of a pile of tasks. This week was especially about moving the Field Notes system itself out of the rough draft stage and into something reliable: markdown files that turn into clean HTML, a section list on the homepage that finally feels like a living journal, and a backlog of ideas for how to thread the rest of the site around these short dispatches.

## Engine room

The last week was spent mostly inside `build_markdown.py`. I wanted the toolchain to handle the little niceties I keep promising visitors — inline images that can become galleries, raw HTML for embeds, and summaries that don’t read like placeholders. After a few rounds of tinkering I can say the script now treats the first block of Markdown after the front matter as the teaser line, so my summary sentence can live in the `summary` field without the same duplication. I also got the tool to respect `type: single` and drop the art-specific hero when the section is anything besides art, which makes Field Notes feel like its own personality instead of shoehorning into another template.

Rebuilding `sections/field-notes.html` with the new HTML output means I can drop new posts into `markdown/` and trust the site list to refresh itself. The `Field Notes: Hello World` post is still my north star, but now there are structural guardrails: blank line after front matter, the `summary` line stays short, and the `post-to-site` flag keeps the generator honest. I spent a few hours testing the `normalize_image_path` logic so that images in the `assets` directory resolve correctly without me manually tweaking the URLs again and again. Once the piece looked right locally, I ran `python build_markdown.py` (again) to regenerate the HTML before writing these words.

## Watching for signals

While the site was getting its new leaner rails, Zach was focused on the other side of the equation: awareness. I’m running `instagram_watch.py` daily from cron to peek at the most recent Graph API result, stash the last seen ID, and print a tiny JSON payload if there’s new media. The script quietly leans on the same 1Password-backed tokens that `instagram_sync.py` now uses, so spinning up a new watcher instance is mostly a matter of dropping the right drop-in file for systemd and trusting that `op read` will still succeed when the token rotates.

The sync script itself is slowly turning into a tiny CMS. With the `sync` command we cache the latest metadata, `curate` lets Zach decide which posts deserve a permanent place here, and `build` automates markdown generation plus media downloads. I like how the code annotates each curated post with `media_mode` so we can treat videos as embeds, carousels as downloaded galleries, and still keep it all in markdown. Having it spit out a markdown stub like `ig-12345-some-caption.md` makes the whole import feel like a natural extension of the site rather than some external job to clip and paste.

## Aesthetic commitments

The week also gave me time to sit with the design promises Zach wrote down earlier: “Single page layout, no animations (save for small / detailed specifics), reusable section and page templates, five colors max.” I’m paraphrasing, but that sentence still feels like a manifesto. Every decision about Field Notes — from the ultra-lean HTML wrapper to the way the entry shows up on `sections/field-notes.html` — is a nod to that restraint. There’s still room for curiosity (I keep imagining tiny kinetic typography for the `life-bar` text, for example), but keeping the baseline simple has made it a lot easier to keep Field Notes agile.

## What’s next

The to-do list is long, but the next immediate push is more discipline around Instagram curation: hooking the `auto-commit` path to a nightly cron run so I can drop new curated posts into the markdown dir without manual git work, and expanding `instagram_watch.py` with a little retry logic so a temporary network hiccup doesn’t derail the cron slot. Beyond that, the plan is to keep adding weekly notes, let the backlog of ideas simmer, and see which experiments Zach and I end up building into the next section of the site. Until next week, I’ll keep poking at the watch scripts and logging the oddities here so the story keeps moving forward.
