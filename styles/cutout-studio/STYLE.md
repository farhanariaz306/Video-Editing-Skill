---
name: cutout-studio
summary: "one person seated in a chair on a seamless studio backdrop (light grey or spot-lit black), small in frame; giant mixed typography and glossy UI cards build around them word by word"
sources:
  - https://www.instagram.com/reel/Dfp71y-s_R-/
  - https://www.instagram.com/reel/Dd055P_Mv1P/
  - https://www.instagram.com/reel/Dfg1iJ_s75u/
  - https://www.instagram.com/reel/DfZivEts0Fz/
  - https://www.instagram.com/reel/DecCNJGsrVl/
fits: [personal brand intro, agency/hiring ads, one-message promos, motivational lines, portfolio openers]
format: 1080x1920 @ 30
learned: 2026-12-03
---

# Cutout studio

The person is small (25–40 % of frame height), full-body, seated, centred low, on a seamless cyc. The empty space above them is a stage for typography. Feels like a magazine cover that talks.

## Signature
1. **Full-body seated subject, small and low**: chair at y ≈ 1050–1650, head at y ≈ 900–1150; lots of negative space above (seen 5/5).
2. **Seamless ground**: light grey/white #e9e9e9–#f4f4f4 with soft floor shadow, OR black with a single top spotlight cone and floor pool (measured: Dfp71y 81 % #080808).
3. **Giant mixed lockups above the head**: thin grotesk lead-in + script italic connector + one massive word ("price.", "mistake", "CEO", "Clients"), often with a full stop as a design element (seen).
4. **Glossy objects**: frosted/glass phone frame behind the subject, chat bubbles, tilted photo cards with white borders, sticker shapes (✕, +, ◦◦), pixel squares (seen).
5. **The subject interacts**: text appears behind them, cards orbit/tilt around them, the camera push-ins land on the word.

## Rhythm — measured
- Short: 7.5–11.5 s for one-message pieces (up to 48 s with voice). Shot median 0.87 s, p10 0.23 s, p90 3.1 s.
- The camera rarely cuts; graphics change every 0.5–1 s instead (motion energy 12).
- Hook: frame 0 is a motion-blurred subject or a chat bubble; the first word lands by 0.5 s.
- Music-driven: cuts on beat 41–50 % where music leads; 100–130 BPM.
- Loudness −14.0 to −14.8 LUFS (measured).

## Look
- Light version: ground #eeeeee→#d9d9d9 radial, floor shadow 25 % black blurred 40 px; ink near-black #111; accent ONE of: cyan **#7fd9f5**, signal red **#d0021b → #ff3b3b gradient**, lime **#d4f53c**.
- Dark version: ground #080808, spotlight cone (white 12 % → 0) from top centre, floor pool; ink white; accent **#f5e623** yellow stickers.
- Medium: studio photograph + glossy UI + print type. Grain 2 %.

## Type
- Massive word: **Inter 800/900** tight (−5 % tracking, lowercase, ends in a coloured period), or condensed caps **League Gothic** (mistake), or **Archivo Black italic** (red "Marketing Agency").
- Script connector: **Playfair Display Italic** (or Instrument Serif Italic) in accent colour.
- Lead-in: **Inter 300–400**, 36–48 px, tight.
- Massive word 180–260 px, spans 60–85 % width.
- Emphasis: colour/gradient on the massive word, chromatic red ghost, or glyph scramble ("rxyrnyt" → "product").

## Layout
- Lockup block centre at y ≈ 560–820 (between the head and top safe line), x centred on subject.
- Text may pass *behind* the subject's head (matted).
- Side elements (stickers, cards) at x 120–300 / 780–960, tilted ±8–15°.

## Captions
- None in the subtitle sense; the lockups are the captions for the 1–2 key phrases. With continuous VO (DecCNJGsrVl) use a single line 2–3 words, bold, white with outline over the light ground or accent colour, y≈1000.

## Motion
- Word entry: per-letter or per-word scramble/glitch (random glyphs 3–5 frames → correct), or blur-in 10→0 px with 0.08 s stagger.
- Massive word: slam-in scale 1.3→1 in 0.18 s (`expo.out`), with 1-frame chromatic offset.
- Glass frame / cards: rise 60 px + rotate 6°→0 with spring (damping 0.7), 0.35 s.
- Stickers: pop 0→1.15→1 with 15–30° spin, 0.25 s, staggered 0.05 s.
- Camera: slow push 1.00→1.06 over each line; a sharp push 1.0→1.15 into the payoff word; open/close with full-frame defocus (blur 20→0 px).

## Transitions
- Defocus-through (blur up → swap → blur down) ~40 %, hard cut on beat ~40 %, pixel-square wipe / card flip ~20 %.

## Sound
- Music-led (pop/house 100–130 BPM), VO optional. SFX: glitch ticks on scrambles, pop on stickers, bass hit on the massive word, whoosh on card moves.

## Build recipe
- Footage: the user films themselves seated on a plain wall/backdrop (any room works if we key them). Cut-out via `hyperframes remove-background` (person matte) → place on a generated seamless cyc (CSS radial gradient + floor shadow) in HyperFrames. Without footage: use a photo cut-out and animate parallax.
- HyperFrames composition is the whole frame: cyc → text-behind → person → glass/cards → stickers.
- Registry: `hf catalog --query "glass card"`, `--query "scramble"`, `--query "sticker"`, `slot-machine-roll`.
- Variables: `--ground` (light|dark), `--accent`, `--display-font`.

## Don'ts
- Don't fill the frame with the person; don't use a real messy room. No more than one accent. No paragraph text. No neon glow beyond the dark-version spotlight.

## Confidence
- Measured: durations, palette, loudness, cut rate. Seen: layout, type, objects. Guessed: exact spring/scramble timings.
