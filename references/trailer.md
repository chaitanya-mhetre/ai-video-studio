# Trailer mode (cinematic product trailer + brand reveal)

For a film that has to **land on a stage or a launch page**: a demo-day opener, a product launch, a pitch.
It sells a story with one hero, not a feature list. First written for a hospital-software demo day
(one patient, one missed check, a 5-minute film plus a 15-second "product universe" logo reveal).

Everything in SKILL.md still applies: the VO is the clock, cues hang off words, stills before Veo,
contact-sheet QA, −14 LUFS, licences and sources. This file changes only **pacing, cut rhythm, sound and the
reveal**.

## Differences from the documentary film

| | Film (default) | Trailer mode |
|---|---|---|
| Story | explains | **dramatises**: one hero, one stake, one payoff; features appear only when the story needs them |
| Shape | scenes in order | cold open → stakes → **title reveal** → acts (each opens on a title card) → montage → finale → **post-credits sting** |
| Length | 3–8 min | 90 s cut first, then 3–5 min; standalone reveal 15 s / 6 s / 3 s |
| Hook | by 2 s | by 2 s, **re-hook at every act card** (a new question or a number) |
| Cuts | dissolves ≤18 f, few hard cuts | **calm inside acts**; hard cuts on music hits; **montage panels 3–6 f** in the hero moment only |
| Text | titles on cue words | **title slams**: one short line per card, centred, big, tracked out slightly, held 1.2–2 s |
| Sound | music bed + ducking | **sound design leads**: riser → silence (6–12 f) → hit; sub drops under title cards; whooshes on panel moves |
| Expressive moments | one | still **one** — the reveal and the montage count as a single hero sequence |

## Structure (5-minute template — scale down proportionally)

| Beat | Time | Purpose | Craft |
|---|---|---|---|
| Cold open | 0:00–0:20 | stake in one number + one question | black, a single sound (heartbeat, clock), white text cards, a hit per card |
| Stakes | 0:20–0:40 | show the problem world | 2–3 generated plates/clips with one `LOOK`; drone rising |
| **Title reveal** | 0:40–0:55 | the brand arrives | see "Brand reveal" below |
| Act 1–3 | 0:55–3:40 | the hero's journey through the real product | real captures cropped big, slow pushes, cursor eased; act title card at each start |
| Montage | 3:40–4:20 | breadth: "it does all of this" | 1–2 s cuts accelerating, a text card every 3–4 cuts, music at its peak |
| Finale | 4:20–4:45 | payoff for the hero | slow push, music resolves, logo + tagline + team |
| Post-credits | 4:45–5:00 | the line people repeat afterwards | black, one spoken line from the product (assistant voice, notification), cut to black |

## Brand reveal ("product universe" logo opening)

The technique of a big studio-logo opening, built from **your own** footage. Never imitate a real studio's
sequence: not its fanfare, colour palette, page-flip look or letterforms.

1. **0–2 s:** black → one accent element (a pulse line, a spark) that continues the cold open.
2. **2–10 s:** real product clips on floating 3D panels flying past the camera, accelerating
   (start ~12 f per panel, end ~3 f), each with a 1–3-word silver feature title. Order = the user's journey,
   not the menu order.
3. **10–13 s:** the camera pulls back: the panels are revealed **inside giant extruded brand letters** (footage
   mapped onto the letter faces).
4. **13–15 s:** footage fades out of the letters → metallic/glass logo, one light sweep, tagline. Hard hit,
   then silence.

Exports: 15 s master (4K if the rest of the film is 1080p, so it survives a projector), plus 6 s and 3 s
cuts that keep only steps 3–4.

### Building it in Remotion
- **3D:** add `@remotion/three` (React Three Fiber) for this composition only. Extrude the logotype from an
  SVG path (`SVGLoader` + `ExtrudeGeometry`) or use `Text3D` from `@react-three/drei` with a converted font,
  then put video textures on the faces. Use the video-texture hook that your installed `@remotion/three` version
  documents, so frames stay deterministic. Drive the camera from `useCurrentFrame()`; never use `useFrame`
  timing, which renders non-deterministically.
- **2.5D fallback** (faster render, nearly as good): CSS `perspective` + `rotateY/translateZ` panels for the
  fly-through; for "footage inside letters", render the clips under an SVG `<mask>` of the logotype and scale
  the mask from full-frame to logo size; add a gradient sheen sweep for the glass finish.
- **Cost:** 3D at 4K is slow. Render the reveal once at 720p for approval, then at 4K with lower concurrency;
  keep it a separate composition so the film doesn't re-render it.

## Sound design (trailer grammar)

| Moment | Sound | Mix |
|---|---|---|
| Cold-open cards | single low hit per card | −10 dB under nothing; silence between |
| Before every title | riser 1–2 s → **silence 6–12 f** → hit | the silence is the effect; don't fill it |
| Montage panels | short whoosh per panel, alternating L/R pan ±0.3 | duck music 3 dB on whooshes |
| Logo | sub drop + metallic shimmer | the loudest moment; master still −14 LUFS integrated |
| Under VO | music ducks to −18 dB under speech, 0.2 s ramps | VO always intelligible |

Licences go in `public/ATTRIBUTION.md` like any other asset. Generated "epic trailer" music is fine;
**anything imitating a known theme or studio fanfare is not.**

## Writing trailer lines
- Cards: ≤7 words, no punctuation except a final full stop or question mark.
- Narration: present tense, short sentences, one idea each. The VO says what the screen can't.
- One real statistic at most, with its source on screen and in ATTRIBUTION.md. Never a number "for effect".
- Claims match what exists today. A feature that is in a sandbox is captioned "sandbox", never shown as live.

## Trailer-specific QA (in addition to render-and-qa.md)
- [ ] Muted, the first 8 s still read (text alone carries the hook).
- [ ] Every act opens on a card, and every card lands on a hit (±2 f).
- [ ] Montage panels are real product footage, and each one shows something that works today.
- [ ] Nothing resembles a real studio's logo sequence, music or typography.
- [ ] The post-credits line works on its own, as a clip someone would share.
- [ ] The 90 s cut stands alone: hook, reveal, hero moment, payoff, sting.
