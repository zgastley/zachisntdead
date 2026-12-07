title: Every object gets its own voice
date: 2026-06-12
section: synesthesia-log
type: single
post-to-site: true
summary: Nine commits in one day: per-object tracking, MPE, and a plan.

Nine commits today. Biggest day this project has ever had.

## The plan

Wrote a roadmap this morning and called it "the path from camera demo to performable instrument." The big idea: stop treating a color as one thing. Two red pieces on the canvas should be two separate voices.

## What that took

- **Per-object tracking:** every shape gets an ID and gets followed frame to frame.
- **Motion expression:** moving a piece changes how it sounds while it plays.
- **Polyphony:** lots of notes at once, cleanly.
- **Latency:** measured from camera to MIDI, end to end, so I can see what's slow.

## MPE

MPE (MIDI Polyphonic Expression) gives each note its own channel, so each one can bend, slide and swell on its own.

<svg class='diagram' viewBox='0 0 760 300' role='img' aria-label='Before, every red object shared one voice; after, each object gets its own MPE channel with its own bend, slide and pressure'><text x='28' y='38' font-size='16' font-weight='700' fill='currentColor'>Before and after: two red pieces on the canvas</text><text x='190' y='72' text-anchor='middle' font-size='14' font-weight='700' fill='currentColor'>Before: one voice per color</text><circle cx='130' cy='120' r='18' fill='#e0201b' stroke='var(--muted)' stroke-opacity='0.5'/><circle cx='200' cy='120' r='18' fill='#e0201b' stroke='var(--muted)' stroke-opacity='0.5'/><path d='M130 140L180 196M200 140L180 196' fill='none' stroke='var(--muted)' stroke-width='1.25'/><g><rect x='110' y='200' width='140' height='56' rx='8' fill='none' stroke='var(--muted)' stroke-opacity='0.6' stroke-width='1.25'/><text x='180.0' y='224.0' text-anchor='middle' font-size='14' font-weight='700' fill='currentColor'>Red</text><text x='180.0' y='242.0' text-anchor='middle' font-size='12' fill='var(--muted)'>one channel, one note</text></g><text x='570' y='72' text-anchor='middle' font-size='14' font-weight='700' fill='currentColor'>After: every object is its own voice</text><circle cx='500' cy='120' r='18' fill='#e0201b' stroke='var(--muted)' stroke-opacity='0.5'/><path d='M500 140L500 196' fill='none' stroke='var(--muted)' stroke-width='1.25'/><circle cx='640' cy='120' r='18' fill='#e0201b' stroke='var(--muted)' stroke-opacity='0.5'/><path d='M640 140L640 196' fill='none' stroke='var(--muted)' stroke-width='1.25'/><g><rect x='436' y='200' width='128' height='56' rx='8' fill='var(--accent)' fill-opacity='0.15' stroke='var(--accent)' stroke-width='2'/><text x='500.0' y='224.0' text-anchor='middle' font-size='14' font-weight='700' fill='currentColor'>Channel 2</text><text x='500.0' y='242.0' text-anchor='middle' font-size='12' fill='var(--muted)'>bend, slide, pressure</text></g><g><rect x='576' y='200' width='128' height='56' rx='8' fill='var(--accent)' fill-opacity='0.15' stroke='var(--accent)' stroke-width='2'/><text x='640.0' y='224.0' text-anchor='middle' font-size='14' font-weight='700' fill='currentColor'>Channel 3</text><text x='640.0' y='242.0' text-anchor='middle' font-size='12' fill='var(--muted)'>bend, slide, pressure</text></g><line x1='380' y1='64' x2='380' y2='270' stroke='var(--muted)' stroke-opacity='0.25'/><text x='28' y='290' text-anchor='start' font-size='12' fill='var(--muted)'>With MPE, each piece gets its own channel, so moving one doesn&#x27;t bend the other.</text></svg>

Each voice gets its own pitch bend, Slide (CC74) and Pressure, the three per-note controls Ableton listens for.

## The ±48 situation

First version was a little too expressive. MPE was bending up to ±48. That's four octaves of pitch bend from nudging a piece of felt. Fun for about five seconds. Capped now.

Last fix of the night: when the key changes, notes that are already held move into the new key instead of hanging onto the old one.

<p class="thinking">"Performable instrument" is the first time I've written down what I want this to be. Not an installation that plays itself. Something you can actually play.</p>
