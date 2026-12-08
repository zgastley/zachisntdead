title: I'm bad about checking in code
date: 2025-10-12
section: synesthesia-log
type: single
post-to-site: true
summary: 42 files and 7,596 lines in one commit. Don't be like me.

The commit message says it all: "Major update -- UI and color logic changes. I'm bad about checking in code."

42 files. 7,596 new lines. 3,410 of those are just the web UI. One commit. Don't be like me.

The big change is how it decides what a color even is. It used to only check hue ranges. Now there are options:

<svg class='diagram' viewBox='0 0 760 296' role='img' aria-label='HSV and LAB color detection, a calibration tool for LAB, and a hybrid where either one is enough'><defs><marker id='cs-arrow' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill='var(--muted)'/></marker></defs><text x='28' y='38' font-size='16' font-weight='700' fill='currentColor'>Three ways to decide what counts as “blue”</text><g><rect x='250' y='70' width='210' height='76' rx='8' fill='none' stroke='var(--muted)' stroke-opacity='0.6' stroke-width='1.25'/><text x='355.0' y='96.0' text-anchor='middle' font-size='14' font-weight='700' fill='currentColor'>HSV</text><text x='355.0' y='114.0' text-anchor='middle' font-size='12' fill='var(--muted)'>hue ranges, the original</text><text x='355.0' y='130.0' text-anchor='middle' font-size='12' fill='var(--muted)'>way it saw color</text></g><g><rect x='250' y='166' width='210' height='76' rx='8' fill='none' stroke='var(--muted)' stroke-opacity='0.6' stroke-width='1.25'/><text x='355.0' y='192.0' text-anchor='middle' font-size='14' font-weight='700' fill='currentColor'>LAB</text><text x='355.0' y='210.0' text-anchor='middle' font-size='12' fill='var(--muted)'>closer to how people</text><text x='355.0' y='226.0' text-anchor='middle' font-size='12' fill='var(--muted)'>see color differences</text></g><g><rect x='28' y='166' width='180' height='76' rx='8' fill='none' stroke='var(--muted)' stroke-opacity='0.6' stroke-width='1.25'/><text x='118.0' y='192.0' text-anchor='middle' font-size='14' font-weight='700' fill='currentColor'>Calibration</text><text x='118.0' y='210.0' text-anchor='middle' font-size='12' fill='var(--muted)'>click a color in the feed</text><text x='118.0' y='226.0' text-anchor='middle' font-size='12' fill='var(--muted)'>to get its LAB values</text></g><g><rect x='530' y='118' width='202' height='76' rx='8' fill='var(--accent)' fill-opacity='0.15' stroke='var(--accent)' stroke-width='2'/><text x='631.0' y='144.0' text-anchor='middle' font-size='14' font-weight='700' fill='currentColor'>Hybrid</text><text x='631.0' y='162.0' text-anchor='middle' font-size='12' fill='var(--muted)'>runs both; either one</text><text x='631.0' y='178.0' text-anchor='middle' font-size='12' fill='var(--muted)'>is enough to count</text></g><path d='M210 204H248' fill='none' stroke='var(--muted)' stroke-width='1.25' marker-end='url(#cs-arrow)'/><path d='M462 108L528 140' fill='none' stroke='var(--muted)' stroke-width='1.25' marker-end='url(#cs-arrow)'/><path d='M462 204L528 172' fill='none' stroke='var(--muted)' stroke-width='1.25' marker-end='url(#cs-arrow)'/><text x='28' y='276' text-anchor='start' font-size='12' fill='var(--muted)'>Each color can use its own method, picked in the web UI.</text></svg>

Also added logging, so when it plays the wrong note I can at least see why it thought that was a good idea.

<p class="thinking">The studio is not going to have my lighting. LAB and the calibration tool are me getting nervous about that, five days before the demo.</p>
