# Learn a style from references

The user sends reference videos (links or files), style frames (images) or both and says "learn this", "make it like this", or names the style. Goal: a reusable `styles/<slug>/STYLE.md` that can drive a video on **any** topic.

## 1. Measure (per video)
```bash
python3 .claude/skills/studio/scripts/analyze_reference.py <url-or-file> --name <slug> [--transcribe]
```
Several references of one style → run each into its own sub-folder (`--out styles/<slug>/ref2`) or keep one main and note the others. `--transcribe` for talking/narrated videos (words/s, caption pacing). Images: copy into `styles/<slug>/frames/` and read them directly.

What you get: cut times + average shot length, palette and accent hexes, tone (light/dark, contrast), motion energy per second, loudness, tempo and % of cuts on the beat, speech rate, `hook.jpg` (first 3 s at 4 fps), `shots.jpg` (one frame per shot), full frames.

## 2. Look (the numbers miss the taste)
Open `hook.jpg`, `shots.jpg` and 4–8 frames. Write down, as a stranger would:
- What frame 0 shows; how the first second earns the next.
- The medium: what the world is made of (real footage, flat vector, 3D, paper, UI, type-only…).
- Type: family class (grotesk / condensed / serif / mono / hand), weight, case, size share of the frame, where it sits, how many words per screen.
- Captions: words per group, emphasis method, position, box/stroke/shadow.
- Transitions: which kinds, and what causes each.
- Camera: punch-ins, drifts, shakes, speed ramps.
- What is **never** there (no glow? no gradients? never centred?) — Don'ts make a style as much as Do's.

## 3. Separate style from content
Shared across references = style. Specific to one video's subject (a product, a city, a person) = content, leave it out. If only one reference, mark uncertain traits `guessed`.

## 4. Write the profile
Copy `styles/_TEMPLATE/STYLE.md` → `styles/<slug>/STYLE.md`. Every claim gets a confidence: **measured** (from analysis.json), **seen** (read off frames), **guessed**. Translate into build terms: fonts that are bundled with HyperFrames or free to embed (nearest match, say so), registry blocks to start from (`hyperframes catalog`), exact eases/durations, hexes.

## 5. Prove it
Build a 3–5 s test clip in the style on a neutral topic (`new_project.sh <slug>-test`), render, then compare:
```bash
python3 .claude/skills/studio/scripts/analyze_reference.py projects/<slug>-test/renders/<file>.mp4 --name <slug>-test --out projects/<slug>-test/review/analysis
```
Compare shot length, palette, energy and loudness with the reference, and put stills side by side. Fix what differs; repeat at most 3 times. Then show the user the test clip + a side-by-side still and ask "does this feel like your reference?" — save the profile only after a yes (or note what they said in STYLE.md).

## 6. Commit
Commit `STYLE.md`, `analysis.json`, `ANALYSIS.md` only. Media stays local (git-ignored: the repo is public and the clips belong to their creators).
