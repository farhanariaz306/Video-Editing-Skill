---
name: <style-slug>
summary: <one line a stranger could picture, e.g. "high-contrast creator explainer: white ground, black condensed caps, one acid-green accent, cuts every 1.2 s">
sources: [<links or file names of the references this was learned from>]
fits: [<kinds of content this style suits: explainer, product, talking head, story, data, …>]
format: <1080x1920 @ 30 | …>
learned: <YYYY-MM-DD>
---

# <Style name>

Every value is either **measured** (from `analysis.json`) or **seen** (read off the sheets/frames). Mark which. A number beats an adjective.

## Signature (what makes it recognisable)
3–5 moves that, if missing, make it stop being this style.
1.
2.
3.

## Rhythm — measured
- Shot length: mean __ s, median __ s, range __–__ s; cuts/s __ (by thirds __)
- Hook: first change at __ s; what frame 0 shows: __
- Something new every __ s; holds on __ (payoff, text, …)
- Tempo __ BPM; cuts on beat __ %

## Look
- Ground: `#____` (+ texture/grain __ %) — seen/measured
- Ink: `#____` · Accent(s): `#____` used only on __
- Palette roles: __
- Brightness __ · saturation __ (measured)
- Medium: what the world is made of (paper, footage, UI, 3D, flat vector, photo collage…)

## Type
- Display: <face or closest bundled/Google font> · weight __ · case __ · size __ % of frame height · tracking __
- Body/labels: __
- Emphasis: how one word is singled out (colour, box, scale, underline, font swap)

## Layout
- Where text sits (y range in px on 1080×1920), alignment, margins
- Density: words on screen at once __; elements per frame __
- Safe zone respected? __

## Captions (if any)
- Words per group __, position __, case __, style (box, outline, pop, karaoke…), emphasis rule __

## Motion
- Entrances (name them with numbers: e.g. "per-word blur 6→0 px, 0.13 s, 0.07 s stagger")
- Camera: punch-ins (scale __→__ in __ s), pans, shakes, speed ramps
- Eases by role: enter __ · move __ · exit __
- Continuous motion while holding: __

## Transitions
- Kinds and share (e.g. 60 % hard cut on beat, 25 % whip, 15 % zoom-through)
- What causes each

## Sound
- Music: feel, tempo, where it changes; voice: type, pace (__ words/s)
- SFX: which actions get them, how many per 10 s
- Loudness __ LUFS (measured)

## Build recipe (how to reproduce it in this repo)
- Engine: HyperFrames (default) / Remotion / video-use over footage
- Registry items to start from: `npx hyperframes catalog --query "…"` → __
- Fonts to load (`assets/fonts/` @font-face): __
- Variables: ground, ink, accent, display font — so a brand can be swapped in

## Don'ts
What would break this style (and generic defaults it must avoid).

## Confidence
- Measured: __ · Seen: __ · Guessed (verify on the next reference): __
