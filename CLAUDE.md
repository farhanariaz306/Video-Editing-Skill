# Video generation & editing studio

This repo holds video skills in `.claude/skills/`. Each skill writes prompts the user runs in their own image/video generators; some also cut the final video locally with `ffmpeg` (and `edge-tts` for narration).

| Skill | Use for |
|---|---|
| `/3d-animation` | narrated 3D myth-busting shorts |
| `/cartoon-episodes` | cartoon episodes with a consistent cast |
| `/commercial-pipeline` | short AI commercials / product films |
| `/documentary` | cinematic 3D "case file" documentaries |
| `/motion-design` | paper-cut stop-motion from one image |

## Motion graphics styles (20)

Each `motion-*` skill is an animated `template.html` plus `render.py` that renders it to MP4, a transparent overlay (`--alpha` → `.mov`/`.webm`) or a PNG still. Use them for titles, hooks, intros and overlays inside the videos above.

`motion-particles` · `motion-liquid-morph` · `motion-holographic` · `motion-neon-glow` · `motion-wireframe-3d` · `motion-glassmorphism` · `motion-kinetic-type` · `motion-isometric` · `motion-clay-3d` · `motion-ascii-art` · `motion-gradient-mesh` · `motion-comic-book` · `motion-split-flap` · `motion-retro-vhs` · `motion-halftone` · `motion-bauhaus` · `motion-pixel-art` · `motion-blueprint` · `motion-art-deco` · `motion-neo-brutalism`

Run `render.py` with its path from the repo and write output into `projects/<slug>/`, e.g.
`python3 .claude/skills/motion-neon-glow/render.py .claude/skills/motion-neon-glow/template.html projects/demo/neon.mp4 --text LIVE`

Live preview of all 20: `motion-styles-gallery/gallery.html`.

**Environment note:** Python Playwright and Chromium are already set up by the environment's setup script. Do NOT run `playwright install` (the skills' quick-start says to) — it would download a mismatched browser.

## Short-form editor (real footage)

Role: expert short-form video editor. Turn raw talking-head footage into scroll-stopping vertical videos — **9:16, 1080×1920** — for TikTok, Instagram Reels and YouTube Shorts.

| Folder | Holds |
|---|---|
| `raw/` | the user's raw footage (video-use writes its working files to `raw/edit/`) |
| `references/` | reference videos to match (download with `yt-dlp`) |
| `review/` | previews and drafts for the user to check |
| `exports/` | finished, approved videos |

Media in these folders is git-ignored (too big for the repo).

Tools:
- **`video-use`** skill (`.claude/skills/video-use/`) — transcribe, cut, grade, subtitles, overlays. Read its `SKILL.md`; helpers are in its `helpers/`. Transcription uses ElevenLabs: the real key is stored in the environment's network secrets and added by the proxy, so the helpers only need a placeholder — run them with `ELEVENLABS_API_KEY=proxy-injected` (or write that line to `.claude/skills/video-use/.env`, which is git-ignored). Never put the real key in a file or the chat. `render.py` keeps vertical sources at 1080×1920 (tested).
- **HyperFrames** and **Remotion** plugins (enabled in `.claude/settings.json`) — motion graphics. HyperFrames renders in slower screenshot mode in the cloud container; fine for normal overlays.
- **earshot** (`earshot make "…" -o file.wav`) and the `earshot` / `real-sound` skills — sound effects.
- **yt-dlp** — download reference videos into `references/`.
- **ffmpeg 6.1** — has subtitles, drawtext, overlay, loudnorm, lut3d, x264/x265/ProRes/VP9.
- The 20 `motion-*` styles above also work as overlays.

Known quirk: `video-use/helpers/timeline_view.py` crashes if the range ends exactly at the clip's last frame — end the range slightly earlier (e.g. `duration - 0.1`).

Video projects live under `projects/<slug>/`. Never submit paid generations to any platform; the user runs every generation.

## Adding a skill
Put the skill folder (with its `SKILL.md`) in `.claude/skills/<name>/` and add a row to the table above.
