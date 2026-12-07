title: Dang, I forgot about this
date: 2025-09-16
section: synesthesia-log
type: single
post-to-site: true
summary: Sixteen months later: a web UI, scales, chords, and a plan to make it sound like music.

Dang, I forgot about this. Life is crazy sometimes. My last commit was May of last year. Sixteen months. Cool cool cool.

Anyway, I'm back, and I came back hungry. One commit tonight added a web UI, a scale manager, chord detection, a timing engine, performance metrics and a memory pool for the detection loop. Then two more commits before I stopped. I'm calling it a new journey, mostly because that's what I typed in the commit message.

## The problem

I started this round by writing specs first, like a grown-up. The problem statement says it better than I would:

<blockquote>The chords sound poor because they don&#39;t follow proper musical theory.</blockquote>

That's it. That's the whole problem. It can see colors just fine. It just doesn't sound like anything you'd want to listen to.

## What's new

- **Scales:** every color now plays a note from the chosen scale and root, so whatever's in frame stays in key.
- **Chords:** overlapping colors build a chord, and the bigger the overlap, the richer the chord.
- **Timing:** notes can snap to the beat at a set BPM.
- **A real control panel:** in the browser, instead of sliders in an OpenCV window.

## Rhythm

There are five patterns for when a color plays inside a bar:

<svg class='diagram' viewBox='0 0 760 330' role='img' aria-label='Five rhythm patterns: downbeat, backbeat, all beats, a syncopated pattern that is really beats one and three, and random at thirty percent'><text x='28' y='38' font-size='16' font-weight='700' fill='currentColor'>The five rhythm patterns, one bar of four beats</text><text x='268.0' y='62' text-anchor='middle' font-size='12' fill='var(--muted)'>beat 1</text><text x='364.0' y='62' text-anchor='middle' font-size='12' fill='var(--muted)'>beat 2</text><text x='460.0' y='62' text-anchor='middle' font-size='12' fill='var(--muted)'>beat 3</text><text x='556.0' y='62' text-anchor='middle' font-size='12' fill='var(--muted)'>beat 4</text><text x='204' y='95.0' text-anchor='end' font-size='14' font-weight='700' fill='currentColor'>Downbeat</text><rect x='226' y='70' width='84' height='40' rx='6' fill='var(--accent)'/><rect x='322' y='70' width='84' height='40' rx='6' fill='none' stroke='var(--muted)' stroke-opacity='0.4'/><rect x='418' y='70' width='84' height='40' rx='6' fill='none' stroke='var(--muted)' stroke-opacity='0.4'/><rect x='514' y='70' width='84' height='40' rx='6' fill='none' stroke='var(--muted)' stroke-opacity='0.4'/><text x='204' y='143.0' text-anchor='end' font-size='14' font-weight='700' fill='currentColor'>Backbeat</text><rect x='226' y='118' width='84' height='40' rx='6' fill='none' stroke='var(--muted)' stroke-opacity='0.4'/><rect x='322' y='118' width='84' height='40' rx='6' fill='var(--accent)'/><rect x='418' y='118' width='84' height='40' rx='6' fill='none' stroke='var(--muted)' stroke-opacity='0.4'/><rect x='514' y='118' width='84' height='40' rx='6' fill='var(--accent)'/><text x='204' y='191.0' text-anchor='end' font-size='14' font-weight='700' fill='currentColor'>All beats</text><rect x='226' y='166' width='84' height='40' rx='6' fill='var(--accent)'/><rect x='322' y='166' width='84' height='40' rx='6' fill='var(--accent)'/><rect x='418' y='166' width='84' height='40' rx='6' fill='var(--accent)'/><rect x='514' y='166' width='84' height='40' rx='6' fill='var(--accent)'/><text x='204' y='239.0' text-anchor='end' font-size='14' font-weight='700' fill='currentColor'>“Syncopated”</text><rect x='226' y='214' width='84' height='40' rx='6' fill='var(--accent)'/><rect x='322' y='214' width='84' height='40' rx='6' fill='none' stroke='var(--muted)' stroke-opacity='0.4'/><rect x='418' y='214' width='84' height='40' rx='6' fill='var(--accent)'/><rect x='514' y='214' width='84' height='40' rx='6' fill='none' stroke='var(--muted)' stroke-opacity='0.4'/><text x='204' y='287.0' text-anchor='end' font-size='14' font-weight='700' fill='currentColor'>Random</text><rect x='226' y='262' width='84' height='40' rx='6' fill='var(--accent)' fill-opacity='0.3' stroke='var(--accent)' stroke-dasharray='3 3'/><text x='268.0' y='286.0' text-anchor='middle' font-size='11' fill='var(--muted)'>30%</text><rect x='322' y='262' width='84' height='40' rx='6' fill='var(--accent)' fill-opacity='0.3' stroke='var(--accent)' stroke-dasharray='3 3'/><text x='364.0' y='286.0' text-anchor='middle' font-size='11' fill='var(--muted)'>30%</text><rect x='418' y='262' width='84' height='40' rx='6' fill='var(--accent)' fill-opacity='0.3' stroke='var(--accent)' stroke-dasharray='3 3'/><text x='460.0' y='286.0' text-anchor='middle' font-size='11' fill='var(--muted)'>30%</text><rect x='514' y='262' width='84' height='40' rx='6' fill='var(--accent)' fill-opacity='0.3' stroke='var(--accent)' stroke-dasharray='3 3'/><text x='556.0' y='286.0' text-anchor='middle' font-size='11' fill='var(--muted)'>30%</text><text x='28' y='316' text-anchor='start' font-size='12' fill='var(--muted)'>“Syncopated” is coded as beats 1 and 3, which is about as on-the-beat as it gets.</text></svg>

Yes, "Syncopated" is beats 1 and 3 right now. Syncopation is hard, okay. There's swing and groove in there too, in theory.

<p class="thinking">I want this to sound like music, not a science fair project. I don't totally know what it turns into yet, but it starts with it sounding good.</p>
