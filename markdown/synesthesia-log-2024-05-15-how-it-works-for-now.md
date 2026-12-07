title: How it works (for now)
date: 2024-05-15
section: synesthesia-log
type: single
post-to-site: true
summary: Wrote a README like a responsible adult.

Woke up and wrote a README like a responsible adult. Added a license too. Nobody is going to read either, but they're there.

Here's the whole thing right now:

<svg class='diagram' viewBox='0 0 760 230' role='img' aria-label='Version one: webcam, OpenCV, one goroutine per color, gomidi into Ableton'><defs><marker id='v1-arrow' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill='var(--muted)'/></marker></defs><text x='28' y='38' font-size='16' font-weight='700' fill='currentColor'>Version one: one goroutine per color, straight to MIDI</text><g><rect x='28' y='70' width='152' height='80' rx='8' fill='none' stroke='var(--muted)' stroke-opacity='0.6' stroke-width='1.25'/><text x='104.0' y='106.0' text-anchor='middle' font-size='14' font-weight='700' fill='currentColor'>Webcam</text><text x='104.0' y='124.0' text-anchor='middle' font-size='12' fill='var(--muted)'>one frame at a time</text></g><path d='M182 110H210' fill='none' stroke='var(--muted)' stroke-width='1.25' marker-end='url(#v1-arrow)'/><g><rect x='212' y='70' width='152' height='80' rx='8' fill='none' stroke='var(--muted)' stroke-opacity='0.6' stroke-width='1.25'/><text x='288.0' y='106.0' text-anchor='middle' font-size='14' font-weight='700' fill='currentColor'>OpenCV</text><text x='288.0' y='124.0' text-anchor='middle' font-size='12' fill='var(--muted)'>checks each hue range</text></g><path d='M366 110H394' fill='none' stroke='var(--muted)' stroke-width='1.25' marker-end='url(#v1-arrow)'/><g><rect x='396' y='70' width='152' height='80' rx='8' fill='var(--accent)' fill-opacity='0.15' stroke='var(--accent)' stroke-width='2'/><text x='472.0' y='98.0' text-anchor='middle' font-size='14' font-weight='700' fill='currentColor'>One goroutine</text><text x='472.0' y='116.0' text-anchor='middle' font-size='12' fill='var(--muted)'>per color, counting</text><text x='472.0' y='132.0' text-anchor='middle' font-size='12' fill='var(--muted)'>frames and area</text></g><path d='M550 110H578' fill='none' stroke='var(--muted)' stroke-width='1.25' marker-end='url(#v1-arrow)'/><g><rect x='580' y='70' width='152' height='80' rx='8' fill='none' stroke='var(--muted)' stroke-opacity='0.6' stroke-width='1.25'/><text x='656.0' y='98.0' text-anchor='middle' font-size='14' font-weight='700' fill='currentColor'>gomidi</text><text x='656.0' y='116.0' text-anchor='middle' font-size='12' fill='var(--muted)'>plays that color&#x27;s</text><text x='656.0' y='132.0' text-anchor='middle' font-size='12' fill='var(--muted)'>notes into Ableton</text></g><text x='28' y='190' text-anchor='start' font-size='12' fill='var(--muted)'>Two sliders in the window decide when a color counts: how big it has to be,</text><text x='28' y='208' text-anchor='start' font-size='12' fill='var(--muted)'>and how many frames in a row it has to stay in view.</text></svg>

I also wrote down what I think each color should sound like. There's no science here. Vibes only.

- **Black:** silence, or very low
- **White:** bright and high
- **Red:** strong, mid to upper
- **Blue:** cool, mid to lower
- **Yellow:** bright and cheerful
- **Purple:** rich and deep
- **Green:** calm
- **Orange:** warm
- **Pink:** gentle
- **Grey:** neutral

Every color gets a short list of notes it's allowed to play. Blue gets C in three octaves: 60, 72 and 84. Very cool, very blue.

<p class="thinking">This is probably a weekend toy. But I already gave it a README, so who knows.</p>
