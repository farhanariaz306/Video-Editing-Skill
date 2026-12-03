# Video generation & editing studio

This repo holds video skills in `.claude/skills/`. Each skill writes prompts the user runs in their own image/video generators; some also cut the final video locally with `ffmpeg` (and `edge-tts` for narration).

| Skill | Use for |
|---|---|
| `/3d-animation` | narrated 3D myth-busting shorts |
| `/cartoon-episodes` | cartoon episodes with a consistent cast |
| `/commercial-pipeline` | short AI commercials / product films |
| `/documentary` | cinematic 3D "case file" documentaries |
| `/motion-design` | paper-cut stop-motion from one image |

Video projects live under `projects/<slug>/`. Never submit paid generations to any platform; the user runs every generation.

## Adding a skill
Put the skill folder (with its `SKILL.md`) in `.claude/skills/<name>/` and add a row to the table above.
