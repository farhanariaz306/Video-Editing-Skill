---
name: split-panel
summary: "creator explainer: the top half is a designed graphic panel (numbered cards, terminal, logos, demo footage), the bottom half is the talking head; bold caption line sits on the seam"
sources:
  - https://www.instagram.com/reel/DgAz_lZxCcu/
  - https://www.instagram.com/reel/DgDB9hSDVzK/
  - https://www.instagram.com/reel/DgJpiEkAVBR/
  - https://www.instagram.com/reel/DceFNdVM-NG/
  - https://www.instagram.com/reel/DeZ3P_8NeHT/
fits: [listicles, tool/app explainers, AI/tech news, how-tos, "3 things" videos, product demos with a presenter]
format: 1080x1920 @ 30
learned: 2026-12-03
---

# Split panel

The workhorse explainer. Information lives in a designed panel; the person proves it's real. Readable on mute because every claim has a visual.

## Signature
1. **Two zones**: panel y 0–~900 (≈ 45–50 %), face y ~900–1920 — or the face is boxed in a rounded card bottom-centre with the panel above (DgAz). Full-face shots only for hook/CTA (seen 5/5).
2. **Numbered structure**: "3 open-source repos", "5 AI marketing secrets", "01 · SKILL 01 OF 05" header strip; a progress bar/counter ("2 of 3") updates per item (seen).
3. **Seam caption**: one line of bold caps (Inter 800, white, soft shadow, 40–48 px) at the seam y≈ 900–960, 2–3 words, word-synced (seen DgJp, DceF).
4. **Real proof in the panel**: terminal with typing, app UI, logos, screen recordings, product renders — each item = one panel layout.
5. **Consistent card system** per video: one corner radius, one shadow, one accent.

## Rhythm — measured
- Long-ish: 35–80 s. Shot median 0.67 s, p10 0.13 s, p90 3.5 s — the panel changes fast while the face shot holds.
- Speech 2.9–3.8 words/s, starts ≤ 0.25 s. Hook line contains the number and the promise.
- Panel changes every 1.5–3 s (each spoken noun gets a visual).
- 123–152 BPM bed; ~30–45 % of cuts on beat. Loudness −14.1 to −14.3 LUFS (measured).

## Look
Two palettes seen — pick by brand:
- **Warm cream**: ground #f6f3ee / #fcfcfb, ink #1f212b, accent terracotta **#d2694f → #e07a5f** (cards with inner shadow and 3D tilt), serif italic accent text in terracotta (seen DgAz).
- **Clean grid**: ground #f4f4f2 with faint 40 px grid, ink #111, mono labels, accent per brand (DgDB).
- **Bold colour field**: saturated full-bleed panel (#1f3ff5 electric blue, #0b5d3b green) with white UI (DgJp).
- Face zone: natural room, warm practicals, shallow depth of field.

## Type
- Headline in panel: **Inter 700**, 56–72 px, sentence case; second line in **Playfair Display Italic** inside a terracotta highlight bar (white text).
- Numbers: huge italic serif numerals on cards (**Playfair Display Italic 900**, 120–200 px).
- Labels/header strip: **IBM Plex Mono / JetBrains Mono** 18–22 px caps, letter-spaced 8 %.
- Seam caption: **Inter 800** caps 40–48 px, white with 0 2 12 rgba(0,0,0,.5).
- Terminal: **JetBrains Mono** 22–26 px.

## Layout
- Panel content inside x 80–1000, y 120–860; seam caption centred at y≈ 920; face card radius 28–36 px.
- Pixel mascot/sticker at the panel/face boundary for personality (DgAz) — optional.
- One idea per panel; ≤ 12 words in the panel.

## Captions
- Seam caption: 2–3 words, UPPERCASE, word-by-word pop (scale 0.9→1, 0.08 s) synced to speech; hidden when the panel already shows the same words.

## Motion
- Panel swaps: cards flip/slide in with 3D tilt (rotateY 25°→0, 0.4 s `power3.out`), stagger 0.08 s for 1-2-3 cards; outgoing slides up 40 px + fade 0.2 s.
- Terminal: typed at 40–60 chars/s with cursor; progress bar fills on `power2.inOut`.
- Logo row (TikTok/Shorts/Reels/X): pop stagger 0.06 s.
- Face: gentle push 1.00→1.05 over each item; punch 1.0→1.12 on the hook and CTA.
- Full-screen takeover for the hook demo (first 1–3 s) then collapse into the panel (scale 1→0.5 + move up, 0.35 s).

## Transitions
- Within the panel: slide/flip per item (most). Between zones: none — the split is permanent. Hook→body: collapse-to-panel. Body→CTA: face card expands to full screen.

## Sound
- VO-led; light electronic bed 120–150 BPM at ~0.12; SFX: click on card pop, typing on terminal, whoosh on panel swap, ding on the count-up.

## Build recipe
- `video-use`: cut the talking head (remove pauses → 2.9–3.8 w/s).
- HyperFrames full-frame composition at 1080×1920: top panel scenes timed to word timestamps (`hf transcribe` / video-use transcript), bottom = the cut footage as a `<video>` clip (cropped 1080×1020 or boxed card). Seam caption via caption block restyled.
- Registry: `number-wheel` / counters, terminal/typing blocks, logo rows, `caption-highlight`.
- Variables: palette (cream|grid|colour-field), `--accent`, `--card-radius`.

## Don'ts
- Don't put the face in the top half. Don't use the panel for paragraphs. Don't change the card system mid-video. No subtitles at the bottom over the face.

## Confidence
- Measured: lengths, speech rate, loudness, cut stats. Seen: layout, palettes, type. Guessed: exact tilt/typing speeds.
