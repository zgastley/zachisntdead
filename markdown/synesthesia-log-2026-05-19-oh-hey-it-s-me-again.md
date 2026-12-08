title: Oh hey, it's me again
date: 2026-05-19
section: synesthesia-log
type: single
post-to-site: true
summary: Seven months later. Hold mode, spatial mode, and no more stuck notes.

Oh hey. Seven months this time. That's less than last time, so I'm calling it growth.

Two commits today:

- **Hold mode:** a note can sustain for as long as its color stays in view, instead of pulsing.
- **Spatial mode:** where something sits on the canvas shapes how it sounds.
- **All notes off on exit:** quitting no longer leaves Ableton droning into the void.
- **Race fixes and a calibration UI:** fewer threads stepping on each other, easier setup.

Spatial mode is the one I'm into:

<svg class='diagram' viewBox='0 0 760 380' role='img' aria-label='Spatial mode: left to right picks the octave from 3 to 6, top to bottom picks the velocity from loud to quiet'><text x='28' y='38' font-size='16' font-weight='700' fill='currentColor'>Spatial mode: where something sits decides how it sounds</text><rect x='170' y='70' width='420' height='236' rx='8' fill='none' stroke='var(--muted)' stroke-opacity='0.6' stroke-width='1.25'/><line x1='275.0' y1='70' x2='275.0' y2='306' stroke='var(--muted)' stroke-opacity='0.2' stroke-dasharray='3 4'/><line x1='380.0' y1='70' x2='380.0' y2='306' stroke='var(--muted)' stroke-opacity='0.2' stroke-dasharray='3 4'/><line x1='485.0' y1='70' x2='485.0' y2='306' stroke='var(--muted)' stroke-opacity='0.2' stroke-dasharray='3 4'/><text x='222.5' y='328' text-anchor='middle' font-size='12' fill='var(--muted)'>octave 3</text><text x='327.5' y='328' text-anchor='middle' font-size='12' fill='var(--muted)'>octave 4</text><text x='432.5' y='328' text-anchor='middle' font-size='12' fill='var(--muted)'>octave 5</text><text x='537.5' y='328' text-anchor='middle' font-size='12' fill='var(--muted)'>octave 6</text><text x='380.0' y='350' text-anchor='middle' font-size='12' font-weight='700' fill='currentColor'>left to right: low to high</text><text x='156' y='84' text-anchor='end' font-size='12' fill='var(--muted)'>127 (loud)</text><text x='156' y='306' text-anchor='end' font-size='12' fill='var(--muted)'>10 (quiet)</text><text x='156' y='192.0' text-anchor='end' font-size='12' font-weight='700' fill='currentColor'>velocity</text><circle cx='250' cy='120' r='18' fill='#e0201b' stroke='var(--muted)' stroke-opacity='0.5'/><circle cx='420' cy='230' r='26' fill='#1f4fb4' stroke='var(--muted)' stroke-opacity='0.5'/><circle cx='520' cy='150' r='14' fill='#f2d518' stroke='var(--muted)' stroke-opacity='0.5'/><text x='610' y='124' text-anchor='start' font-size='12' fill='var(--muted)'>Red: low and loud</text><text x='610' y='154' text-anchor='start' font-size='12' fill='var(--muted)'>Yellow: high and loud</text><text x='610' y='234' text-anchor='start' font-size='12' fill='var(--muted)'>Blue: higher and quieter</text></svg>

<p class="thinking">The live demo made me think of the canvas as a space, not just a palette. Where you put something should matter as much as what color it is.</p>
