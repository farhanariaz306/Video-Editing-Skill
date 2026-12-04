# Video studio

Any video, any topic or industry: make it from scratch, edit real footage, match a reference, or learn a style. **Every video request goes through the `studio` skill** (`.claude/skills/studio/SKILL.md`) — it routes the job, picks the look, writes a SPEC, builds, and reviews before showing anything.

## Where things are
| Path | What |
|---|---|
| `.claude/skills/studio/` | the director: routing, look, SPEC, review gate; `scripts/analyze_reference.py`, `scripts/new_project.sh`; `references/` (modern-shortform, quality-bar, learn-style, spec-template) |
| `styles/` | style library learned from the user's references (`styles/<slug>/STYLE.md`); `_TEMPLATE/` for new ones |
| `.claude/skills/video-use/` | editing real footage: transcribe, cut, grade, captions, overlays |
| HyperFrames plugin | the motion/composition engine (HTML + GSAP → MP4/WebM), registry of ~450 blocks, TTS, transcribe, audio checks |
| Remotion plugin | React-based alternative when asked |
| `earshot`, `real-sound` skills | sound effects, ambience, soundtrack sourcing |
| `/commercial-pipeline` `/documentary` `/3d-animation` `/cartoon-episodes` `/motion-design` | prompt writers for AI generators the user runs themselves |
| `archive/motion-styles/` | 20 old canned templates — parts bin only, never a whole video (preview: `motion-styles-gallery/gallery.html`) |
| `projects/<slug>/` | one folder per video (HyperFrames project + BRIEF, SPEC, review/) |
| `raw/` `references/` `review/` `exports/` | user footage · reference videos · drafts to check · approved finals (media git-ignored) |

## Quality bar (always)
- Default output 1080×1920, 30 fps; text and heroes inside y 288–1248, x 120–888; frame 0 is the hook.
- One coherent look per video, from: a saved style → the brand → a reference → the subject's own medium. Never the generated defaults (dark void + glow, purple gradients, cream editorial, stitched stock templates, everything centred/fading up).
- SPEC before building, style-frame check before the full build, `check` + `snapshot --review` + critic before showing. Full list: `.claude/skills/studio/references/quality-bar.md`.
- Sound measured to -14 LUFS / TP ≤ -1 dBTP; say it was measured, not heard.

## Environment
- Tools are reinstalled by the environment setup script: ffmpeg 6.1, Python Playwright (matched to the preinstalled Chromium — **never run `playwright install`**), yt-dlp, librosa, earshot, edge-tts, kokoro-onnx, HyperFrames + Remotion plugins (`.claude/settings.json`).
- HyperFrames CLI: `node $(ls -d /root/.claude/plugins/cache/hyperframes/hyperframes/*/skills | tail -1)/hyperframes/scripts/plugin-cli.mjs <cmd>`.
- ElevenLabs key lives in the environment's network secrets; run helpers with `ELEVENLABS_API_KEY=proxy-injected`. Never print a key or put one in a tracked file.
- `video-use/helpers/timeline_view.py` crashes if the range ends exactly on the last frame — end at `duration - 0.1`.
- edge-tts needs the proxy CA patch already in `.claude/skills/3d-animation/scripts/voice.py`.

## Rules
- **Content scope:** the user is in Pakistan. Use only international or Pakistani content — footage, people, voices, languages (English, Urdu), places, currency (PKR/USD), examples and music. No Indian content.
- Never submit paid generations; the user runs them.
- The repo is public: commit text only (skills, STYLE.md, analysis.json, SPEC, compositions) — no footage, references, renders or secrets.
- Adding a skill: put it in `.claude/skills/<name>/SKILL.md` and add it to the table above.
