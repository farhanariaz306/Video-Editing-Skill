---
name: editorial-collage
summary: "faceless poster-design motion: cut-out photographic objects (glasses, keys, statues, a TV, a lightbulb) on paper or deep black, big condensed or serif type, one red accent, print marks — each beat is a magazine poster that moves"
sources:
  - https://www.instagram.com/reel/DLCcWGBpQlV/
  - https://www.instagram.com/reel/DXtv0xbEcFD/
  - https://www.instagram.com/reel/DZ-FCpvqI9P/
  - https://www.instagram.com/reel/DamzkLfAFYy/
  - https://www.instagram.com/reel/DekGW1-tCoi/
  - https://www.instagram.com/reel/DaFpCXMTmnc/
  - https://www.instagram.com/reel/Dd4GknTo9C_/
fits: [faceless explainers, brand manifestos, quotes, concept videos, agency showreels, educational ideas, product metaphors]
format: 1080x1920 @ 30
learned: 2026-12-03
---

# Editorial collage

The most "designed" family. No presenter: ideas are told with **visual metaphors** — a real object photographed and cut out (glasses = "invisible", key = "structure solves it", torn notebook = "weak script", boulder on a man at a desk = pressure, one lit figure in a crowd = standing out). Type and print furniture (crop marks, barcodes, tiny body copy, registration crosses) make every frame a poster.

## Signature
1. **One object per idea**, photographic, cut out, with a real soft shadow, often huge and partly out of frame; it *moves physically* (falls, rotates in 3D, gets pinned, cracks) (seen 7/7).
2. **Big type that interacts**: words sit behind/through objects (text through the lens of glasses), get struck through, circled in red, or enlarged past the frame ("STAND" 3× frame height) (seen).
3. **Print furniture**: tiny 7–10 pt body paragraphs, crop/registration marks, barcodes, "XZ X4" coordinates, dotted guides, page numbers, footer credits (seen 6/7).
4. **Restricted palette**: paper white/grey + black + ONE red (#8b1a1a / #b40e0e / #d0021b); or deep black + white + one colour (seen; measured sat 0.16).
5. **Swiss rhythm**: each beat is a new poster composition; strong asymmetry, red circle/disc behind subject (DamzkLfAFYy).

## Rhythm — measured
- 15–35 s. Median shot 0.87 s, p10 0.13 s, p90 2.8 s; 0.3–1.5 cuts/s. Highest motion energy of all families (16.1): the camera and objects are always moving.
- First change ≤ 0.2 s in 4/7 (first cut 0.07–4.1 s); something new every 0.8–1.5 s.
- Music-driven, no VO in most (wps n/a): 86–112 BPM cinematic/ambient hybrid, cuts on beat 20–50 %.
- Loudness −14.1 to −14.3 LUFS; peaks hot (up to +1.6 dBTP measured — we stay ≤ −1).

## Look
- Paper version: ground #eeeeee→#f4f4f4 with subtle paper fibre/scan texture (4–6 %), vignette 10 %; ink #111; accent red **#8b1a1a** (condensed caps) / **#c8102e** (underlines, circles).
- Dark version: #0a0a0a with heavy grain (6–8 %), hard top light, objects in B/W, accent one cold or warm colour (cyan crowd light, green brand).
- Cream version: #f8ecd9 ground with B/W cut-outs and one warm orange (DXtv).
- Objects: B/W or desaturated photos (sat < 0.25) so the red accent rules.

## Type
- Condensed caps headline: **League Gothic** / **Oswald 700**, red or black, 160–260 px, often cropped by the frame.
- Serif display: **Playfair Display** 400/700 + Italic for connectors ("if your script is", "Solves it"); **EB Garamond** for quotes.
- Neutral: **Inter 400** for small lines ("Your content is"), 40–56 px.
- Furniture: **IBM Plex Mono** 12–16 px caps; body 14–18 px Inter, 6–10 lines, justified-left.
- Emphasis: red hand-drawn circle around a word, red strike-through line, word inside a torn paper scrap, outlined echo stack.

## Layout
- Poster grid: 12-col with 60 px margins; main object off-centre (40/60), headline counter-weighted.
- Furniture sits at the edges (y < 200, y > 1650) — outside the reading zone, so it can be tiny.
- Max one headline + one connector + furniture per beat.

## Captions
- None (music-driven). If VO is added: the headline IS the caption — 1–3 words per beat, words land on the spoken word.

## Motion
- Objects: 3D-feeling rotation (rotateX/Y 20–40° easing to rest, 0.6–1 s `expo.out`), fall-in with motion blur, slow orbit/drift (2–4 % scale per beat). Depth parallax between object, type and furniture layers (0.6× / 1× / 1.2×).
- Type: blur-in 16→0 px with slight scale 1.1→1 (0.25 s); letters typed for furniture; headline reveals with a mask wipe; red line draws on (`power2.inOut`, 0.3 s).
- Camera: constant slow push; transitions as fast zoom-through into the object (lens of glasses, keyhole, TV screen).
- Glitch accents: 2–3 frame RGB split or scan-line on a hit.

## Transitions
- Zoom-through-object ~35 %, defocus/blur swap ~30 %, hard cut on hit ~25 %, paper tear / page flip ~10 %. Each has a cause in the object.

## Sound
- Cinematic bed (pulses, risers, sub hits) 85–110 BPM; SFX: paper rustle, pen scratch, camera shutter, glass clink, whoosh on zoom-through, deep hit on the headline. 3–6 per 10 s.

## Build recipe
- HyperFrames full composition. Objects: (1) user images, (2) photo cut-outs via `media-use` (stock/HeyGen images when signed in + local background removal), or (3) image prompts the user generates (studio writes them: "isolated photographic <object>, soft studio light, on white, high detail"), then cut out.
- Layer system per beat: paper/black ground → furniture → back type → object (with drop shadow 0 30 60 rgba(0,0,0,.25)) → front type → red marks.
- Fonts: League Gothic, Oswald, Playfair Display, EB Garamond, Inter, IBM Plex Mono (all bundled).
- Registry: `vfx-shatter` (cracks), whip-pan / zoom transitions, typing text.
- Variables: `--ground` (paper|black|cream), `--accent`, metaphor list per beat (in SPEC).

## Don'ts
- No colourful photos, no more than one accent, no stock icons or emoji, no centred-everything layouts, no gradients. Never an object that doesn't mean something — every object is the metaphor of that line.

## Confidence
- Measured: rhythm, energy, palette, loudness. Seen: type, furniture, metaphors. Guessed: exact 3D-rotation timings; depth requires good cut-outs.

## Proven — test clip 2026-12-03 (`projects/test-editorial-collage`)
6.4 s, "Direction beats speed." Measured against the refs: motion energy 11.7 (refs 12.4–19.7), saturation 0.02, −14.0 LUFS / −1.3 dBTP. Lessons:
- First pass measured 6.9 energy / 1.9 s median shot — **too calm**. What fixed it: a hard-cut macro insert (scale 2.7× into the object for 0.5 s), camera push 1→1.10 per beat, furniture parallax drift, object rotation through the beat. Aim for a new composition every ≤ 1 s.
- Text over a busy object loses contrast → put it on a **torn paper scrap** with a drop shadow (in-style), and give the red headline a 10 px paper-coloured stroke (`paint-order: stroke fill`).
- Keep the lead line on a layer above the camera so inserts don't cut it short (hold ≥ 0.5 s + 0.3 s/word).
- Object cut-outs: `hyperframes remove-background` is trained on people and fails on objects; for round/simple objects use a geometric mask, otherwise a clean product shot on white or a user/AI-generated isolated image.
- Print furniture under 28 px triggers `text_below_floor`/contrast warnings — expected: it is texture, kept outside y 288–1248.
