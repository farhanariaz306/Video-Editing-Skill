# Effects catalogue

Named moves seen in the references (several creators named them aloud — DfC0Cf3PQ8P, DemQeuKsrOD). Use them by name in a SPEC ("SHOT 3: headline storm → frame escape"). Each: what it is · when to use · how to build (HyperFrames unless noted). Any style can borrow them; restyle to the style's type and accent.

## Text
| Effect | What / when | Build |
|---|---|---|
| **Depth lockup** | key word behind the speaker's head; the hero line of a talking head | person matte (`hyperframes remove-background`) over a text layer; text blur 12→0 in 0.15 s |
| **Mixed-type lockup** | small grotesk + italic script + one huge word; any key phrase | three spans, sizes 1 : 1.6 : 4, words timed to transcript |
| **Kinetic hook** | first 1–2 s: the promise slammed word by word | scale 1.3→1 + blur 10→0 per word, 0.12 s, on spoken words |
| **Giant captions** | one or two words filling 80 % width | Inter 900/League Gothic 220+ px, punch-in on the footage underneath |
| **Gravity drop** | words fall from above and bounce-land | y −300→0, spring damping 0.5, stagger 0.06 s |
| **Headline storm** | many headlines/news clips fly in to prove "everyone talks about it" | 6–10 cards, random-but-seeded rotation ±12°, stagger 0.05 s |
| **Glyph scramble** | word resolves from random glyphs (cutout-studio) | per-letter seeded random glyphs for 3–5 frames |
| **Typed terminal / prompt bar** | show a command or prompt being typed | mono text, 40–60 chars/s, blinking caret, key-click SFX |
| **Red circle / strike** | mark the one word that matters (editorial) | SVG ellipse/line, stroke-dashoffset draw 0.3 s `power2.inOut` |
| **Outlined echo stack** | word repeated 3–5× as outlines behind itself | copies with `-webkit-text-stroke`, offset 8–14 px, fading |

## Footage & camera
| Effect | What / when | Build |
|---|---|---|
| **Snap zoom / punch-in** | emphasis on a stressed word | scale 1→1.12 in 0.12–0.15 s, hold, reset at next sentence (ffmpeg `zoompan`/`crop` or CSS on `<video>`) |
| **Digital zoom** | push into a detail of the frame (eyes, screen) | scale to 1.6–2× on `power2.inOut` 0.4 s + light blur |
| **Dolly zoom** | dramatic realisation beat | scale the subject layer up while the background layer scales down (matte required) |
| **Frame escape / frame break** | subject steps out of a card/frame border | footage in a rounded card + matted person layered above the card edge |
| **Studio reveal** | real room fades to a seamless cyc around the person | matte + crossfade background to CSS cyc gradient + floor shadow |
| **Green screen / cut-out** | put the person on any world | `hyperframes remove-background` (people only; objects need a mask or a clean shot) |
| **Zoom portal / zoom-through cut** | zoom into an object/screen and arrive in the next scene | scale 1→8 into the target's centre on `power3.in` 0.35 s, next scene starts at 0.3 scale→1 |
| **Orbit** | elements circle the speaker's head | ellipse path, 3D tilt, items behind the head go under the matte |
| **Liquid glass lens** | magnifying glass bubble over the face/detail | circle with `backdrop-filter: blur() saturate()`, border highlight, slight scale |
| **Insert takeover** | full-screen B-roll for 0.3–1 s on a named thing | cut or wipe; optional thin white light line splitting frame |

## UI & objects
| Effect | What / when | Build |
|---|---|---|
| **Retro OS window + cursor** | "let me show you" moments, nostalgia | window chrome (title bar, OK/Cancel), cursor path `power2.inOut`, click pulse + SFX |
| **Chat takeover / chat bubble** | a question/comment drives the video | bubble with avatar, types in, pop 0.9→1 |
| **Checklist pop** | steps/benefits | rows tick in 0.08 s apart with check draw-on |
| **Growth curve** | results, "it grows" | SVG path draw-on + dot + count-up number |
| **Phone mock-up / reel feed** | show the result as it will look on a phone | phone frame, footage inside, slow tilt |
| **Magazine cover** | person becomes a cover with masthead | masthead text behind head (depth), cover lines, barcode |
| **Paper cutout** | person/object with white sticker border | matte + 12 px white stroke + drop shadow |
| **Storyboard deck / playing grid** | many clips at once, then pick one | grid of cards, the chosen one zooms to full |
| **Before / after cards** | show the edit's value (DdM89KRMPBJ, DfsjIgTj8-9) | two tilted phone cards, "Before" small grey, "After" big with accent badge |
| **NLE timeline / grade slider / eyedropper** | editing tutorials | fake UI tracks; slider drag drives a CSS filter on the footage |
| **Icon strike / jiggle delete** | reject an option | icon shakes ±6° 3×, then red strike line, then falls out |
| **File drop** | "drop your file into X" | file icon flies from corner into a drop zone, zone pulses |
| **Comment CTA** | end card: "Comment X" | accent pill with the keyword, pops on the spoken word, held ≥ 2 s |

## Transitions
Zoom-through object · defocus swap (blur 0→20→0) · whip with motion blur · card flip (rotateY) · collapse-to-panel (full-screen shrinks into the split panel) · pixel-square wipe · paper tear · light-line split · hard cut on the beat.
