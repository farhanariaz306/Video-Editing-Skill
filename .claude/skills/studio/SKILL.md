---
name: studio
description: The front door for every video request in this repo — any topic, industry or format. Make a video from scratch, edit raw footage, add captions/titles/motion graphics, make it "like this reference", or learn a style from example videos and frames. Use for "make a video about…", "edit this", "reel/short/TikTok/ad/explainer/promo", "in this style", "learn this style".
---

# Studio — the video director

One place every request goes. It decides **what kind of job** this is, **what it should look like**, builds it with real tools (HyperFrames, video-use, ffmpeg, earshot, Kokoro/edge-tts), and **checks it like a harsh editor** before anyone sees it. It is not limited to a topic, theme or industry: the look comes from the user's style library, their brand, their reference, or the subject's own world — never from a fixed template.

Read before building: `references/modern-shortform.md` (the baseline grammar), `references/quality-bar.md` (BANNED list + P0 checks). HyperFrames craft lives in the plugin: `<SKILLS>/hyperframes/SKILL.md` and its `references/` (spec, look, motion, captions, sound, review, film, story), where `<SKILLS>` = `ls -d /root/.claude/plugins/cache/hyperframes/hyperframes/*/skills | tail -1`. CLI: `node <SKILLS>/hyperframes/scripts/plugin-cli.mjs <cmd>` (written below as `hf <cmd>`).

## 1. Route the request

| The user gives / asks | Route | Engine |
|---|---|---|
| A topic, script, product, data, idea — no footage | **MAKE** | HyperFrames composition (+ voice, music, SFX) |
| Raw footage (talking head, b-roll, screen recording) | **EDIT** | `video-use` cut/grade/captions → HyperFrames overlays & caption styles |
| "Make it like this video" (one video to match) | **MATCH** | analyze it → STYLE → MAKE/EDIT; to rebuild one video exactly, `reverse-any-video` |
| "Learn this style" / sends refs to keep | **LEARN** | `references/learn-style.md` → `styles/<slug>/` |
| Wants prompts for an AI generator (Seedance/Veo/Kling…) | **GENERATE** | `/commercial-pipeline`, `/documentary`, `/3d-animation`, `/cartoon-episodes`, `/motion-design`; then EDIT the clips they bring back |
| A mix (their clips + graphics + AI shots) | **HYBRID** | EDIT for the spine, MAKE for inserts |

Format defaults: 1080×1920, 30 fps, 15–45 s for social. 16:9 (1920×1080), 1:1, 4:5 when asked or when the platform needs it.

## 2. Decide the look (in this order — first hit wins)
1. **A named or matching style** in `styles/` — read `styles/INDEX.md` first (which style fits which request), then that style's `STYLE.md`; it overrides the baseline. Named moves (depth lockup, frame escape, zoom portal…) are in `styles/EFFECTS.md`.
2. **The brand**: their logo, site, colours, fonts (ask for a site or brand kit; HyperFrames can capture a site).
3. **A reference** they attached this time → run `scripts/analyze_reference.py` on it first.
4. **The subject's own world**: pick a *medium* the subject lives in (a finance story → a trading terminal or a printed statement; cooking → a kitchen counter shot from above; a city → its signage and transit maps; skincare → glass, water, macro skin). Write it as rules of that medium, not a palette.

State the chosen look in one line to the user before building. Never fall back to the BANNED defaults (dark void + glow, purple gradients, cream editorial, stock cards).

## 3. Brief → SPEC (no build before this)
- Ask **only** what changes the film and isn't given: goal/CTA, platform, length, voice or not, must-say facts, brand assets. One message, at most 4 questions; if the user said "just do it", choose and state the choices.
- `bash .claude/skills/studio/scripts/new_project.sh <slug> [WxH]` → `projects/<slug>/` with `index.html`, `BRIEF.md`, `SPEC.md`.
- Fill `SPEC.md` (template in `references/spec-template.md`): every adjective becomes a number. Script first when there is narration — the voice is the clock.

## 4. Gates before the full build (small tests are cheap, full rebuilds are not)
1. **Rough cut first** (EDIT/HYBRID): cut list with flagged words, retakes, fillers and long pauses → user approves → render the rough cut. Graphics never go on an unapproved cut.
2. **Style frames**: 3 stills using real lines — (a) the person/hero with captions, (b) one full-screen text scene, (c) one diagram/graphic — `hf snapshot --at …`. Judge them at phone size (360 px wide sheet). Proceed on "yes"; take specific feedback (font, colour, crop, spacing), never "make it better".
3. **Motion sample**: 5–10 s with synced captions, one animation and sound. On approval it becomes **the standard**: write what was decided back into the style's `STYLE.md` (or the project SPEC) so later videos reuse it.
4. **Scene plan** (`SPEC.md` SHOTS): per scene — time range · words said · person or full-screen visual · design · animation · asset needed · sound cue. Rules: keep the person on screen when they say something personal; switch to graphics for an idea, comparison, process or number; never change what is said to fit a design.
Skip a gate only if the user asked for no check-ins — then self-review against the quality bar instead.

## 5. Build
**MAKE** — follow the `hyperframes` skill contract (clips with `data-start/duration`, one paused GSAP timeline on `window.__timelines`, deterministic, fonts bundled or in `assets/fonts`). Start from registry blocks when they fit (`hf catalog --tag caption-style`, `hf add <block>`) **at their designed length**, then restyle them into the one look — never stitch stock blocks as the whole video and never squeeze a block shorter than designed. Build each beat as a scene in the same world; use the transitions and camera moves from `modern-shortform.md`. For 3+ independent scenes, build them with parallel sub-agents that share `SPEC.md`.

**EDIT** — follow `video-use` (its hard rules: confirm the cut strategy first, word-boundary cuts, 30 ms fades, subtitles last, outputs in `<videos_dir>/edit/`). Transcribe with `ELEVENLABS_API_KEY=proxy-injected`. Then layer: captions in the chosen style (HyperFrames caption blocks or `render.py` SRT), punch-ins on stressed words, b-roll/graphic inserts every 2–4 s, hook title on frame 0. Overlays render as transparent WebM from HyperFrames and composite with `setpts=PTS-STARTPTS+T/TB`.

**Sound**
- Voice: `hf tts --text-file script.txt -v <voice> -o assets/audio/vo.wav` (Kokoro, free, local: `af_heart`, `am_michael`, `bm_george`…) or edge-tts via `.claude/skills/3d-animation/scripts/voice.py`. Get word timings with `hf transcribe` and land text on its word.
- Music: HeyGen catalog via `media-use` if the user is signed in (`npx hyperframes auth login`); otherwise earshot loops or music the user provides. Never pull copyrighted tracks.
- SFX: `earshot make "<sound>" -o assets/audio/<name>.wav` (or `earshot sfx` kit), each with a cause on screen.
- Mix and master to -14 LUFS, TP ≤ -1 dBTP; measure with `hf audio <file> --json` or `ffmpeg -af ebur128=peak=true`.

## 6. Review gate (nothing is shown before this)
1. `hf check --json` → 0 errors; fix warnings or justify them.
2. `hf snapshot --review` → contact sheet + phone-size sheet; look at every frame against `references/quality-bar.md`.
3. If a style or reference was used: analyze the render with `analyze_reference.py` and compare shot length, palette, energy, loudness; put stills side by side.
4. For anything to be published: one critic sub-agent (brief in `quality-bar.md`). Fix P0s, re-render — max 3 passes.
5. Write `projects/<slug>/review/REVIEW.md`: what was measured, open issues, weakest shot.

## 7. Deliver
- Render: `hf render . -o renders/<slug>.mp4` (or `--format webm` for an overlay). Copy drafts to `review/`, approved finals to `exports/`.
- Show the video with `SendUserFile`, plus one line on the look and anything still weak. Iterate on feedback; keep `SPEC.md` current.
- If a video the user liked used a new look, offer once to save it as a style (`styles/<slug>/STYLE.md`).

## Rules
- The user runs every paid generation; never submit to paid platforms. Free local tools (Kokoro, edge-tts, earshot, ffmpeg, HyperFrames render) are fine.
- Reference media, raw footage and renders never go into git (the repo is public). Commit only text: `STYLE.md`, `analysis.json`, `SPEC.md`, compositions.
- Never show or write API keys; ElevenLabs goes through the environment secret (`ELEVENLABS_API_KEY=proxy-injected`).
- Facts on screen must be traceable; if unsure, cut or flag them.
- Don't run `playwright install`.
- The `archive/motion-styles/` templates are a parts bin for one-off overlays, not a way to make a video.
