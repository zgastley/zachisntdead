title: Band mode
date: 2026-10-17
section: synesthesia-log
type: single
post-to-site: true
summary: A year after the first live demo, every color gets a job.

A year ago today was the first live demo. Feels right to be working on it.

## Band mode

Every color gets a job in a band:

<svg class='diagram' viewBox='0 0 760 250' role='img' aria-label='Band mode roles: blue bass, green and violet pads, red lead, yellow and orange arpeggios, indigo drums, cyan color tones'><text x='28' y='38' font-size='16' font-weight='700' fill='currentColor'>Band mode&#x27;s starting lineup: every color gets a job</text><rect x='28' y='64' width='112' height='132' rx='8' fill='none' stroke='var(--muted)' stroke-opacity='0.6' stroke-width='1.25'/><text x='84.0' y='92' text-anchor='middle' font-size='15' font-weight='700' fill='currentColor'>Bass</text><rect x='42' y='112' width='22' height='22' rx='5' fill='#1f4fb4' stroke='var(--muted)' stroke-opacity='0.5'/><text x='72' y='128' text-anchor='start' font-size='12' fill='var(--muted)'>Blue</text><rect x='146' y='64' width='112' height='132' rx='8' fill='none' stroke='var(--muted)' stroke-opacity='0.6' stroke-width='1.25'/><text x='202.0' y='92' text-anchor='middle' font-size='15' font-weight='700' fill='currentColor'>Pad</text><rect x='160' y='112' width='22' height='22' rx='5' fill='#2e9e44' stroke='var(--muted)' stroke-opacity='0.5'/><text x='190' y='128' text-anchor='start' font-size='12' fill='var(--muted)'>Green</text><rect x='160' y='152' width='22' height='22' rx='5' fill='#8a2be2' stroke='var(--muted)' stroke-opacity='0.5'/><text x='190' y='168' text-anchor='start' font-size='12' fill='var(--muted)'>Violet</text><rect x='264' y='64' width='112' height='132' rx='8' fill='none' stroke='var(--muted)' stroke-opacity='0.6' stroke-width='1.25'/><text x='320.0' y='92' text-anchor='middle' font-size='15' font-weight='700' fill='currentColor'>Lead</text><rect x='278' y='112' width='22' height='22' rx='5' fill='#e0201b' stroke='var(--muted)' stroke-opacity='0.5'/><text x='308' y='128' text-anchor='start' font-size='12' fill='var(--muted)'>Red</text><rect x='382' y='64' width='112' height='132' rx='8' fill='none' stroke='var(--muted)' stroke-opacity='0.6' stroke-width='1.25'/><text x='438.0' y='92' text-anchor='middle' font-size='15' font-weight='700' fill='currentColor'>Arp</text><rect x='396' y='112' width='22' height='22' rx='5' fill='#f2d518' stroke='var(--muted)' stroke-opacity='0.5'/><text x='426' y='128' text-anchor='start' font-size='12' fill='var(--muted)'>Yellow</text><rect x='396' y='152' width='22' height='22' rx='5' fill='#f08c1a' stroke='var(--muted)' stroke-opacity='0.5'/><text x='426' y='168' text-anchor='start' font-size='12' fill='var(--muted)'>Orange</text><rect x='500' y='64' width='112' height='132' rx='8' fill='none' stroke='var(--muted)' stroke-opacity='0.6' stroke-width='1.25'/><text x='556.0' y='92' text-anchor='middle' font-size='15' font-weight='700' fill='currentColor'>Drums</text><rect x='514' y='112' width='22' height='22' rx='5' fill='#4b2c96' stroke='var(--muted)' stroke-opacity='0.5'/><text x='544' y='128' text-anchor='start' font-size='12' fill='var(--muted)'>Indigo</text><rect x='618' y='64' width='112' height='132' rx='8' fill='none' stroke='var(--muted)' stroke-opacity='0.6' stroke-width='1.25'/><text x='674.0' y='92' text-anchor='middle' font-size='15' font-weight='700' fill='currentColor'>Color</text><rect x='632' y='112' width='22' height='22' rx='5' fill='#19b5c8' stroke='var(--muted)' stroke-opacity='0.5'/><text x='662' y='128' text-anchor='start' font-size='12' fill='var(--muted)'>Cyan</text><text x='28' y='228' text-anchor='start' font-size='12' fill='var(--muted)'>White, the grays and black start switched off. Every role can be reassigned.</text></svg>

So a canvas isn't just a pile of notes anymore. It's a bass line, some pads, a lead and a beat.

## Other stuff

- **Object sizes:** anything from 0.001% to 100% of the frame can count as an object now.
- **Notes per color:** one to eight, with up to 16 voices at once.
- **Camera picker:** pick the camera from the UI like a normal person.
- **Dynamic tempo:** it used to follow the fastest thing in frame, and tiny specks kept it pinned at top speed. Now it's the average of how fast things are moving, weighted by size. Specks no longer run the band.

## The Ableton bridge

Also started a bridge that talks to Ableton directly instead of just sending it MIDI. First two steps are in.

<p class="thinking">This one comes straight from the demo. People were already treating the colors like instruments, so now they are.</p>
