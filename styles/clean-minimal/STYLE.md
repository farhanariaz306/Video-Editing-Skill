---
name: clean-minimal
summary: "white canvas, thin modern grotesk, one green (or brand) accent, pills and small UI cards drifting in soft depth-of-field; calm, slow, Apple-keynote-like"
sources:
  - https://www.instagram.com/reel/Da0DayIpsie/
  - https://www.instagram.com/reel/DfvBoXwovJx/
  - https://www.instagram.com/reel/DgACXgJNnWU/
  - https://www.instagram.com/reel/DaIq2aZTlln/
fits: [SaaS/product explainers, B2B, finance, consultancy, faceless voiceover, list/compare videos, logo stings]
format: 1080x1920 @ 30
learned: 2026-12-03
---

# Clean minimal

Premium by restraint. One white world, one accent, a continuous camera — scenes morph into each other instead of cutting.

## Signature
1. **Continuous world**: one or two long shots (median shot 1.8 s, Da0Day = 2 shots in 26 s measured); things enter, rearrange and leave inside the same canvas.
2. **White ground #fdfdfd** (90 % of pixels measured) with soft out-of-focus accent shapes in the corners (green rings blurred 40–80 px).
3. **One accent**: green **#50a84b / #2fbf4a** (pills filled), or the brand colour; everything else black/grey.
4. **Thin modern type + pills**: Inter/SF-like 400–500, sentence case; keyword tags in rounded pills (filled accent vs outlined) (seen).
5. **Depth of field**: background cards blurred, focus racks to the active element; UI cards with large soft shadows.

## Rhythm — measured
- 11–40 s; first cut late (1.2–11 s) — the hook is a word on white, not a cut.
- Motion energy lowest of all (5.8): slow, smooth. Something new every 1–1.5 s but small.
- Music 95–170 BPM soft electronic/piano; logo sting fully on beat (DaIq: 100 %).
- Loudness −14.1 to −14.7 LUFS.

## Look
- Ground #fdfdfd; ink #111 (headlines) and #8a8a8a (secondary); accent fills #50a84b with white text, accent tints #d3ecd1.
- Cards: white, radius 20–28 px, shadow 0 20 60 rgba(0,0,0,.08), 1 px #ececec border.
- Optional dark variant for stings: black → one hot colour (yellow #f5b61e), light streak reveal.

## Type
- **Inter 500** headline 64–96 px, tracking −3 %; secondary **Inter 400** 36–44 px grey; occasional **Playfair Display Italic** for one word ("Aren't lo…").
- Pills: Inter 500 28–32 px, padding 14×28, radius 999.
- Emphasis: the word turns accent, or gets a hand-drawn accent ellipse, or becomes a filled pill.

## Layout
- One focal element near centre (y 760–1100); supporting items orbit at 200–350 px distance.
- Generous empty space (≥ 60 % white). Lists stack as pills in two columns, alternating filled/outline.

## Captions
- Faceless VO: the on-screen words are 1–4 word key phrases, not the transcript. Word-by-word fade-blur in.

## Motion
- Everything on `power3.out` / `expo.out`, 0.5–0.8 s; long overlaps (next starts at 40 % of previous).
- Text: per-word blur 8→0 px + y 12→0, 0.07 s stagger; exits by blur-out and camera moving past.
- Camera: continuous slow dolly/zoom (2–4 %/s) and focus-rack (blur 0↔12 px) between elements; whip-pan between sections inside the same white world.
- Line drawings that draw on (clock hand, connectors) via stroke-dashoffset.

## Transitions
- Camera moves within one world (~70 %), morph (pill → card → icon) (~20 %), hard cut only for the end sting (~10 %).

## Sound
- Soft bed; SFX tiny: tick on pill, soft pop on card, airy whoosh on camera moves. 2–4 per 10 s. Optional calm VO (2.3–2.8 w/s).

## Build recipe
- HyperFrames single-scene composition with a camera wrapper (`#world` transformed by the timeline) so moves are continuous; per-element `filter: blur()` for depth.
- Registry: `caption-highlight` (pill emphasis), counters, card blocks, `whip-pan`.
- Variables: `--accent`, `--ground`, `--font`.

## Don'ts
- No dark backgrounds (except the sting), no textures, no heavy fonts, no more than one accent, no fast cuts, no emoji. Don't crowd: one idea at a time.

## Confidence
- Measured: shots, energy, palette, loudness. Seen: type, pills, DOF. Guessed: exact camera speeds.
