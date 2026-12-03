# Quality bar — nothing ships that fails this

Run after `npx hyperframes check --json` passes and before showing anything. Write findings as `t=4.2s · where · problem → exact fix` ranked P0 (breaks the read) / P1 (weakens) / P2 (polish). Fix every P0. A video with an open P0 is not shown as finished.

## BANNED by default (the "generated / template" look)
Unless the style profile, brand or reference uses it on purpose:
- Stock template cards stitched together; any template squeezed below the length it was designed for.
- A black or navy void with small elements floating in the middle; a different unrelated look per shot.
- Glow, bloom, neon, lens flares, orbs, decorative particles; purple/blue or mesh gradients; glass cards.
- Cream paper + serif + italic accent + "01/02" labels + monospace caps + pills (the generated-editorial look).
- Everything centred; everything fading/sliding up; every scene entering the same way; one ease on everything.
- Text that moves while it is read; titles drifting after they land; breathing/pulsing loops as "motion".
- Corner brackets, frame borders, HUD readouts, airport/departure boards or other props that belong to another story.
- Three cards in a row, KPI grids, a title over a dimmed screenshot, a logo docked in a corner.
- Tiny sub-lines nobody can read on a phone; captions covering on-screen words.
- The same whoosh on every cut; 20 effects in 15 s; silent films over 15 s (unless asked).
After each render, name every default it used anyway and add it to the film's BANNED line.

## P0 checks
1. **Frame 0** shows the hook (not black, not empty, not a logo).
2. **Phone read**: every line meant to be read is legible at 360 px wide (`snapshot --review` phone sheet).
3. **Safe zone**: no word or hero outside y 288–1248 / x 120–888 (`check` → `outside_safe_zone`).
4. **One look**: a stranger would say all shots belong to the same video.
5. **Objects read as themselves** without a label (describe each beat frame in one sentence as a stranger would).
6. **Timing**: no line on screen shorter than 0.5 s + 0.3 s/word (`line_unread`); no dead stretch > 3 s (`dead_stretch`).
7. **Captions** (if any) never hidden by overlays, never over faces, in sync (±1 frame on the anchor word).
8. **Sound**: present, -14 LUFS ±1, TP ≤ -1 dBTP, voice above bed, hits within 1 frame of their picture (`npx hyperframes audio <file> --json`).
9. **Facts**: every claim, number and name traced to a source; unsure → cut it or mark it.
10. **Matches the style**: if a style profile was used, put the result beside the reference (`snapshot --at … --against ref.mp4`) — the signature moves are all present.

## P1 checks
Hook lands later than 1 s · a seam that jumps · a soft payoff · two focal points in one frame · subject and ground too close in value · same transition three times running · motion everywhere at once (remove a third) · music fighting the voice.

## The critic
For anything that will be published, spawn one critic sub-agent with only the rendered file, `SPEC.md`, the review sheets and any reference. Brief: *"Roast it as a harsh short-form editor. Verdict in one line, then ranked P0/P1 problems with timecodes and evidence, then the 5 fixes to do first. No praise."* Apply the fixes, re-render, re-check — at most 3 passes, then report what is still open.

## Honest delivery note
Say what was measured vs only looked at; that sound was measured, not heard; the weakest shot and what you'd change; warnings kept on purpose and why.
