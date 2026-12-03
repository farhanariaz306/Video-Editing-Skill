# Video Editing Skill

A Claude Code studio for short-form video on any topic: make videos from scratch, edit raw footage into 9:16 reels, match a reference, and build a library of styles learned from your own examples.

## Use it
Open a Claude Code session on this repo and just ask:

- *"Make a 30 s reel about <topic> for <audience>."*
- *"Edit the clip in raw/ into a 40 s TikTok with captions."* (put footage in `raw/`)
- *"Make it look like this: <link>"*
- *"Learn this style as `clean-finance`"* + reference links/files/frames → saved in `styles/`, then *"make a video about X in clean-finance"*.

The `studio` skill handles every request: it chooses the route (make / edit / match / learn / AI-generator prompts), proposes a look, shows style frames, builds with HyperFrames + video-use, mixes voice/music/SFX, and reviews the result before delivering to `review/` → `exports/`.

## What's inside
See `CLAUDE.md` for the map. Media (footage, references, renders) is git-ignored; only skills, styles and project text are committed.
