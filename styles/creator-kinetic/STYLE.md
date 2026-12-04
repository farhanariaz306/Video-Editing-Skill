---
name: creator-kinetic
summary: "moody talking head in a dark, warm room; huge mixed-type word lockups appear word-by-word with the voice, tucked behind the speaker's head; UI windows and cut-outs pop in on cue"
sources:
  - https://www.instagram.com/reel/DVEPAMoCSdr/
  - https://www.instagram.com/reel/DfP57_npU3i/
  - https://www.instagram.com/reel/DfC0Cf3PQ8P/
  - https://www.instagram.com/reel/DemQeuKsrOD/
  - https://www.instagram.com/reel/DNBUWB3om71/
fits: [talking head, creator tips, coaching, agency/service ads, tutorials, founder content]
format: 1080x1920 @ 30
learned: 2026-12-03
---

# Creator kinetic

Real footage of one person talking to camera, made premium by typography. The person stays the hero; the words become set design around them. (Measured = from `analysis.json`; seen = read off the frames.)

## Signature
1. **Depth lockup**: the key word sits *behind* the speaker's head/shoulders (person matted over the text) — "CO[head]NTENT", "co[cap]ntent". Needs a person matte (seen in 4/5).
2. **Mixed-type lockup**: small grotesk lead-in ("If the", "You know") + italic script/serif connector ("want your", "from scrolling") + one huge heavy word (CONTENT, Prospects, price). Three sizes, ~1 : 1.6 : 4 (seen).
3. **Words land with the voice**: each word appears on the frame it is spoken, with a 2–4 frame motion-blur/defocus entry; nothing appears early (seen, hook sheets).
4. **Cued inserts**: when the speaker names a thing, it appears — retro OS window with cursor click, a cut-out photo, chat bubble, app icons row, checklist card, phone mock-up — then leaves within 1–2 s (seen).
5. **Warm dark grade**: low-key room, practical lights, skin warm, background teal/olive or brown (measured: dark ground, sat 0.39 avg; accents #f0d26e yellow, #d86332 orange).

## Rhythm — measured
- Talking-head shots are long (p90 2.9 s) but insert bursts are very fast: median shot 0.40 s, p10 0.17 s; up to 1.3 cuts/s in the busiest videos, ≈0.2 in calm ones.
- Speech starts at 0.04–0.22 s — **no intro**; 2.2–3.8 words/s (mean ≈ 2.8).
- First graphic within 0.25 s; first hard cut 1.1–7 s (the hook is a lockup over the speaker, not a cut).
- Something new every 1–2 s: a new lockup line, an insert, or a punch-in.
- Length 20–43 s. Loudness −14.1 to −14.9 LUFS (measured), true peak −0.5 to −1.1 dBTP → we master −14 LUFS / −1 dBTP.

## Look
- Ground: the real room, graded low-key; blacks lifted slightly (#10110d–#362f2c), background desaturated teal/olive (#496060) or brown (#3a281e). Practical lamp/monitor glows kept.
- Ink: warm white #fcfcfc for type over dark; accent ONE per video: mustard **#f0d26e/#ffd21f**, acid lime **#c6f432** (gradient lime→yellow on key word), or ember orange **#ff5a1f** (CTA pill).
- Medium: footage + printed-looking type + UI/paper inserts. Grain 2–4 %, vignette 15–25 %.

## Type
- Display (the huge word): heavy condensed sans — **League Gothic** / **Oswald 700** / **Archivo Black** for lowercase-heavy ("price.", "Prospects" uses a heavy grotesk ~800 weight → **Inter 800** tight −4 %).
- Connector: italic script/serif — **Playfair Display Italic** or a Google script face (`Instrument Serif Italic`, `Pinyon Script`) in `assets/fonts/`.
- Lead-in: **Inter 400–500**, sentence case, 0.25× the display size.
- Sizes: display word 8–12 % of frame height (150–230 px), fills 70–90 % of width; caption-only lines 64–80 px bold Inter (white, soft shadow).
- Emphasis: colour (accent), gradient fill, or the word swaps to script.

## Layout
- Lockup centre y ≈ 420–700 (upper third, over/behind the head) or y ≈ 1100–1250 (chest, "caption line" position). Never in the bottom 600 px.
- One lockup at a time; ≤ 6 words on screen.
- Speaker framed medium-close, lead eye near centre line (from DVEPAMoCSdr's own advice), headroom small so text can sit behind the head.

## Captions
- Not classic subtitles. Either (a) word-by-word lockups for the key phrase of each sentence, or (b) a single bold white line (Inter 700, 64–72 px, y≈1150–1250) showing 1–3 words of the current phrase. 2–3 words per group.
- The rest of the sentence is carried by voice; not every word needs text.

## Motion
- Word entry: blur 12→0 px + scale 1.06→1 + opacity 0→1 over 0.12–0.18 s (`expo.out`), 1 word per spoken word.
- Lockup exit: blur 0→10 px + opacity →0 in 0.1 s, or the whole lockup slides up 40 px and fades (exit shorter than entry).
- Insert entry: pop-scale 0.85→1.04→1 (0.25 s, spring damping ~0.6) or slide in from frame edge with 20 px motion blur; cursor moves on `power2.inOut` then click (scale 0.9 pulse).
- Camera: punch-in 1.00→1.12 on stressed words (0.15 s), hold, reset at the next sentence; occasional 1-frame zoom-blur cut.
- Holds: the landed lockup is still; ambient motion = tiny drift of inserts (≤ 8 px/s).

## Transitions
- ~60 % hard cut (jump cuts between sentences, re-framed punch-in), 25 % insert-takeover (full-screen B-roll/photo for 0.3–1 s, sometimes split by a thin vertical light line), 15 % zoom-blur/whip.

## Sound
- Voice upfront. Music bed lo-fi/trap 95–100 or 150–160 BPM, low under voice; cuts on beat ~30–40 % (so cuts follow speech, not music).
- SFX on every insert: whoosh on slide, soft pop on lockup word, mouse click on cursor clicks, keyboard for typed text. ~4–8 per 10 s.

## Build recipe
- Engine: `video-use` for the cut (jump cuts on word boundaries, punch-ins), then a **HyperFrames overlay** (transparent WebM) for lockups and inserts; person matte for depth lockups via `hyperframes remove-background clip.mp4 -o person.webm` → layer order: footage · text · matted person · inserts.
- Registry to start from: `hf catalog --tag caption-style` (caption-editorial-emphasis for lockups, kinetic slam for the single huge word), app/window/cursor blocks for inserts.
- Variables: `--accent`, `--display-font`, `--script-font`, grade LUT.

## Don'ts
- No full-sentence subtitles at the bottom. No neon glow, no purple. No centred everything: lockups stagger left/right with the speaker's eye line.
- Don't let text cover the eyes/mouth unless it's a depth lockup behind the head.
- No insert longer than 2 s; no more than one accent colour.

## Proven — test clip 2026-12-04
Built on an outdoor CC BY travel vlog shot in Pakistan (`projects/test-creator-kinetic`, 15.2 s). Measured: −13.8 LUFS, motion energy 17.7 (refs 15.1), check clean. Lessons:
- **Depth lockup needs a medium shot.** With selfie/close-up footage (head fills ~60 % of the width) the head hides the word — put the big word *in front*, over the cap/forehead band (y ≈ 440–650), eyes always clear. With a medium shot use the matte (`remove-background`).
- **16:9 source → 9:16**: scale the plate to 1920 tall (3413 wide) and pan `x = 540 − faceX × 1.778` with `sine.inOut` keyframes to follow whoever is speaking; a handheld swing to a second person needs no cut.
- **Name card** for a second person: small tracked caps label + heavy name + accent italic second line, chest band.
- **Loudness**: phone/vlog voice needs compression before the limiter (`highpass 80, acompressor −26 dB 3:1, makeup 8`), or the limiter flattens it short of −14.
- **Depth lockup needs an unobstructed head.** When the speaker holds an object up to the lens, the person matte fails (it keys the phone as background). Instead: put the lockup in the top band and **digitally zoom onto the shown object on the spoken word** (scale 1.3, 0.18 s `power3.out`, slow drift, release on the next sentence). This reads as strong as a depth lockup.
- **Lockup line + huge word**: when the hero word lands, lift the lead-in line ~90 px so the two stack as one block (grotesk 64 · italic serif 84 accent · League Gothic 330).
- **Inserts go in the chest band** (y ≈ 870–1240), never across the face — the speaker leans and looks down, so check the insert at 3 timestamps, not 1.
- **Contrast**: outdoor daylight kills the mustard accent over grey buildings (2.2:1). Add a soft local radial scrim (≈60 % black) behind the end lockup, faded in 0.3 s before it — reads as grade, not a box.
- **Safe margin**: lockups at x ≥ 136 px (TikTok left UI); the heavy display word ≤ 132 px for long words like "Alipay" to stay inside x 888.
- Grade: daylight footage can't become the moody warm room; a curve (shadows −0.06) + sat 0.82–0.92 + slight cool shadows / warm highlights keeps it in the family. Prefer indoor footage for this style.
- Words appear only on their spoken frame — remove any leftover group/stagger tween that reveals a line at 0.

## Confidence
- Measured: rhythm, loudness, words/s, palette. Seen: type pairings, depth lockup, motion feel, insert kinds. Guessed: exact blur/scale values (verify with a test clip side by side).
