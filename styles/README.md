# Style library

Each folder is one style learned from your references. A style is reusable on any topic: "make a video about X in the `<style>` style".

```
styles/<slug>/
├── STYLE.md        the profile: signature moves, rhythm, look, type, motion, transitions, sound, build recipe
├── analysis.json   measured numbers (from analyze_reference.py)
├── ANALYSIS.md     the same numbers, readable
└── (local only, git-ignored) source.mp4, shots.jpg, hook.jpg, frames/
```

## Teach a new style

Give Claude one or more reference videos (links or files) or style frames (images) and say *"learn this style as `<name>`"*. The `studio` skill then:

1. Runs `python3 .claude/skills/studio/scripts/analyze_reference.py <url-or-file> --name <slug>` per reference (add `--transcribe` for talking/narrated videos).
2. Looks at `hook.jpg`, `shots.jpg` and the full frames.
3. Writes `STYLE.md` from `_TEMPLATE/STYLE.md` — numbers where measured, marked "seen" where read off the frames.
4. Builds a 3–5 s test clip in the style and compares it side by side with the reference before saving.

Several references of the same style make a better profile: shared traits are the style; the rest is the content.

Reference media is git-ignored because this repo is public and the clips belong to their creators. Only the measured numbers and your written profile are committed.
