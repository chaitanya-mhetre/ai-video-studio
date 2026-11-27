# Motion playbook: what makes a product video look premium

Distilled 2026-10-25 from a frame-level study of 112 SaaS/AI product, launch and explainer videos (8 parallel
analyses of hook frames, 2.5 s beat sheets, 4 fps motion strips and loudness stats; per-batch notes live with the
user's reference folder, `Growth/career/videos/references/_study/notes/`). Techniques are described generically, in our
own words. Never reuse footage, music, scripts, characters or brand assets from references; we only learn the craft.

Timings are at 30 fps and approximate (motion was read from 4 fps strips). Treat numbers as starting points, then
judge on the contact sheet.

## Read first: default register = RESTRAINT (2026-10-25)

`expert-guidance.md` (Apple HIG, IBM Carbon, Material 3, Linear, Netflix timed text, Wistia/Vidyard data, iZotope)
disagrees with the agency-heavy reference set on several points, and the user confirmed glows/glass/pulses read as
"AI/neon". So every film defaults to **restraint**; the agency techniques below are an **expressive** register, allowed
for at most ONE hero moment per film (Carbon: productive motion for UI, expressive only for hero moments).

| Topic | Default (restraint) | Expressive (one hero moment max) |
|---|---|---|
| Background | plain off-white / near-black from the product's tokens, at most one very faint neutral gradient | glow world, tinted blobs |
| Cards | solid surface, neutral soft shadow, 1 px hairline border; no glass, no tinted shadow | glass frame, brand-tinted shadow |
| Colour | one accent, used only where it means something (keyword, the one action); everything else greyscale | gradient text, multiple tints |
| UI | **real capture** at native or ≥2× resolution, cropped to the area that matters, near-flat (≤6° tilt) | rebuilt cards, 10–25° tilt |
| Holds | near-still, timed to reading: hold ≥ characters ÷ 17 s (Netflix adult reading speed ~20 cps) | constant drift |
| Text | whole lines enter with a decelerate ease (Material `(0.05,0.7,0.1,1)`), no bounce, no per-word blur | word-by-word blur, highlighter wipe |
| Transitions | cut or dissolve ≤12 f | zoom-through, iris, wipes |
| Cursor | normal size, or a subtle tap ring on touch UIs | 2–3× cursor with glow |
| Decoration | none: no rings, pulses, orbit lines, particles | hub/orbit with travelling pulses |
| Easing | Material 3: enter `(0.05,0.7,0.1,1)`, exit `(0.3,0,0.8,0.15)`, standard `(0.2,0,0,1)` | springs |

Motion should go unnoticed; if viewers notice it, cut it (Carbon, Apple HIG). Sections 0–7 below still hold for
structure, hooks, pacing, proof and cheap signals; where they prescribe glow/glass/tilt/drift, read them as the
expressive register.

## 0. The ten rules (if you read nothing else)

1. **One calm world.** Restraint: plain product-token background. Expressive: hue family + soft glows. Same world for the whole film; switch only at an act change.
2. **No dead frames.** A hold is fine if it's timed to reading and something meaningful changes (a value, a reply). Dense UI with nothing happening for 2 s+ is the #1 cheap tell; fix it by cropping or cutting, drift only in the expressive register.
3. **Real UI, cropped big; never the whole app tiny.** (Rebuilt cards only for concepts that have no UI, labelled illustrative.) One feature = one card at 30–45 % of frame width, radius 16–24 px, long soft shadow tinted with the brand colour. Readable on a phone.
4. **Focus = blur the rest.** When something matters, the background blurs 8–15 px and dims to 50–70 % while the hero lifts (scale 1.04–1.15, deeper shadow).
5. **One accent.** One brand hue + one accent + one font family. One highlighted keyword per headline, landing last.
6. **Text arrives word by word,** each word fading up from blur; the stagger follows the voice.
7. **Proof moves.** Numbers count up, rings fill, bars grow, prompts type, cursors click; static proof reads as a slide.
8. **Few hard cuts.** Change scenes by zooming through an object, a mask/iris from an element, or a short blur flash, or by following one recurring element across scenes.
9. **Hook by 2 s.** Something specific moves within 6–10 frames; the product category is obvious by ~2 s; first payoff line by ~2.5 s. Never open on a logo, black, or stock footage.
10. **Short and level.** Under 60 s where possible (Wistia: 52 % engagement under 1 min; Vidyard: 65 % finish under 1 min). Master to −14 LUFS integrated, true peak ≤ −1 dBTP; broadcast deliverables −23 LUFS (EBU R128).

## 1. Backgrounds and light

| Technique | Parameters | Remotion |
|---|---|---|
| Glow world | 2–4 radial blobs, 40–60 % of frame width, blur 150–300 px (or radial-gradient falloff), opacity 0.35–0.7, drift 2–5 % of width per second, max 2 hues | absolutely-positioned divs, position from `Math.sin(frame/120)`; one continuous `<Background>` under all scenes |
| Vignette | darker corners, 20–35 % | radial-gradient overlay, `pointer-events:none` |
| Faint grid / dot field | 3–8 % opacity, masked to the centre | `backgroundImage: radial-gradient(...)` + `maskImage` |
| Act change = world change | light ↔ dark or hue shift between problem and solution | cross-fade two background components over 15–20 f |
| Ghost type | the key word huge (50–90 % frame height) behind the subject, blurred 10–20 px, 8–15 % opacity | big `<div>` behind content, slow opposite drift |

Light themes: white/paper base with soft tinted glows (lavender, mint, sky, or the product's own soft tint).
Dark themes: charcoal/navy/teal-black base. Pick from the product's own tokens, never invent.

## 2. Product UI presentation

| Technique | Parameters | Remotion |
|---|---|---|
| Floating card | radius 16–24 px; shadow `0 40px 100px -30px <brand>55` + 1 px inner highlight; never full-bleed | `<Card>` component |
| Glass frame | translucent outer panel 12–24 px larger than the UI, `backdropFilter: blur(20–30px)`, 1 px white edge at 30–50 %, soft shadow; the AI-product signature | wrapper around any card |
| 3D tilt | perspective 1500–1600 px; rotateX 10–25°, rotateY ±8–20°; settles from ~25° to ~8° with a spring on entrance; drift 2–5° over the hold | `transform: perspective(1600px) rotateX() rotateY()` from `spring` + `interpolate` |
| Tilt limits | text must stay readable: ≤15–20° for anything people read; steep (isometric rotateX ~50°, rotateZ −30°) only for tile grids | — |
| Depth tiers | back cards scale 0.6–0.75, blur 6–12 px, opacity 40–60 %; hero sharp; tiers drift at 1 : 0.6 : 0.3 speed (parallax) | three layers with different drift multipliers |
| Crop + punch-in | show the part that matters at 1.5–2.5×, not the whole screen | `transform: scale()` + `transformOrigin` on the feature |
| Satellite chips | chips/avatars/icons overlap a hero card's edges, pop 0→1.08→1 in 10–14 f, stagger 3–6 f, then bob ±3 px | `spring` with mild overshoot (damping ~14) only for chips |
| Lift a row | to explain a step, one row lifts out of the UI (scale 1.04–1.10, shadow deepens), the rest dims | per-row `focus` prop |
| New panel over old | the next panel flies in tilted and settles flat on top of the previous one | stacked `<Sequence>`s with spring transforms |

## 3. Focus and depth

- **Focus pull:** background blur 0→8–15 px + opacity →0.5–0.7 over 10–15 f; foreground springs in ~3 f later, scale 1.04–1.3, shadow deepens. Undo it the same way when the beat ends.
- **Rack focus:** foreground sharp/background blurred, then swap over 12–15 f to move the viewer's eye without a cut.
- **Depth of field on fly-ins:** elements flying toward camera carry 6–12 px blur until they settle.
- Use focus pulls as the main way to call out a detail; arrows and circles look dated.

## 4. Typography

| Technique | Parameters |
|---|---|
| Word-by-word | each word: opacity 0→1, rise 8–20 px, blur 6–12 px→0 over 6–10 f; stagger 4–7 f; ease-out, no bounce; keyword lands last (4–8 f later) |
| Keyword emphasis (pick ONE device per film) | accent colour or gradient text · pill/highlighter bar wiping in behind the word (10–15 f, left→right) · a colour sweep through the letters (grey→accent→ink) · 10–15 % scale punch |
| Echo stack | key word solid in the centre with 2–4 outline copies above/below at 0.35 / 0.2 / 0.1 opacity |
| Letter scramble / blur-in | 8–20 f per word, random 0–10 f per-letter delays; hero words only, never every line |
| Tracking-in | wide letter-spacing tightening to normal over 20–30 f on a single word on a plain world |
| Fast word swap | swap one word every 6–10 f in the hook to set rhythm |

One sans family (two weights), tabular numerals for stats. One accent word per line; boxing several words per line kills the emphasis.

## 5. Proof and interaction

| Technique | Parameters |
|---|---|
| Count-up | 20–50 f, fast-then-slow (exponential ease-out), tabular figures, small scale pulse (1→1.06→1) on landing |
| Ring / arc gauge | sweep over 20–36 f, value counts in sync |
| Bars / chart | grow with 3–5 f stagger; lines draw via stroke-dashoffset over ~45 f |
| Changed value | flashes the accent colour for ~8 f |
| Typed prompt | 1–2 chars/frame (≈ 15–25 cps), blinking caret, then the submit button dips 1→0.92–0.94→1 over 6–8 f, results stagger in 4–8 f later |
| Big cursor | 2–3× normal size (40–60 px); glides 12–25 f on an ease-in-out, slightly curved path; optional push-in to 1.3–1.8× before the click; press squash 6 f; ripple or target glow 6–8 f; screen reacts 2–3 f after |
| Avatar cursor | a small round avatar/role pill on the pointer shows "who does what" |
| Streaming AI text | lines appear token-ish, 2–3 words per 2 f |

## 6. Systems, integrations and flows

- **Hub and orbit:** product in the centre, integrations/tools as badges on 1–2 dashed rings; badges pop 3–4 f apart, connector lines draw on, small pulses travel along them to the hub. This replaces a "logo wall" or a row of tech chips.
- **Connector lines:** SVG path, `strokeDasharray` = length, animate `strokeDashoffset`; a travelling dot (`getPointAtLength`) triggers the destination node's glow on arrival.
- **Swarms:** many small cards/errors/bubbles pop in to show volume or chaos: stagger 2–4 f for chaos, 6–8 f for a list; back ones blurred.
- **Recurring anchor object:** one glossy orb/mark/shape returns at each chapter break and morphs into the logo at the end. Gives the film one throughline.
- **Continuity devices:** an avatar disc travelling between cards, footage playing inside a product-shaped mask, logo letters rising in a staggered wave.

## 7. Transitions and camera

| Transition | Parameters |
|---|---|
| Zoom-through | push into an object/screen, scale 1→3–8 over 15–20 f with ease-in, motion blur at peak speed, land in the next scene |
| Iris / shape mask | circle (or the product's own shape) grows from an element, 12–18 f, strong ease-in-out, no bounce |
| Wipe | diagonal split or brand-colour bands, 8–18 f |
| Blur flash | 3 f blur-out/blur-in between related beats |
| Push into the screen | camera moves into a laptop/phone in a shot until the UI fills the frame (great opener) |
| Single take | some films never cut: one continuous camera move across a large canvas, introducing a new idea every 2.5–4 s |

Camera: always a slow drift (scale 1.02→1.12 over a scene). Different layers drift at different speeds (parallax).
Pacing: a new idea every 2.5–4 s; in hooks, something changes every 6–10 f.

## 8. Hooks (first 3 s), ranked

Strongest:
1. **Real product doing its core action by 1–2 s** (UI flies in tilted and does the thing; typed prompt + click + result).
2. **Problem swarm:** many depth-blurred problem cards/bubbles/errors pop in around the subject, then everything blurs and the product snaps sharp (problem → solution in one beat).
3. **Big number counting** to a meaningful value inside a glass card.
4. **Push into a screen** from the real world until the product fills the frame.
5. **Kinetic question** built word by word on the glow world, keyword last (common, solid, not exceptional).

Weakest: logo first; black or empty frames at 0 s; seconds of stock footage with no product; shocked-face or actor-led setups.

## 9. Story beats that work (30–75 s)

hook (≤3 s) → problem in one visual beat (swarm/chaos) → product snaps into focus → 2–4 features, each = one card + one interaction + one proof number → system/integration orbit → outcome number → one-line promise → end card with ONE call to action (≤3 s hold).
Repeat no layout more than twice; vary card size and camera.

## 10. Cheap signals (avoid)

- Dense UI held still; full-app screenshots with unreadable text; UI tilted past readability.
- Stock "team"/office/server-room footage, stock acting, AI-generated people pasted into cards, flat cartoon characters or mascots that don't match the UI style.
- Clip-art icons, robot/shield/plexus/hexagon "AI" clichés, lens flares, fire presets, confetti.
- Glitch/RGB-split cuts; the same effect repeated many times (typewriter on every line, glow on every card).
- More than 3 visual styles or 3+ saturated colours; blue text on blue.
- Logo walls / clouds of 20+ feature pills.
- Long holds with nothing new; runtimes over 90 s; the same feature layout repeated 3–4 times.
- Logo-first opening, end cards held 10 s or with several CTAs, black frames and watermarks.
- Loudness all over the place: master to −14 LUFS.

## 11. Revision checklist (draft → v2)

The study included one product's first draft and its second version. The second version: replaced a black opening
with a push into the product, cut about twice as fast (median shot ~1.8 s), and put product cues directly on the
footage. On every first cut, ask:
1. Does something move by frame 10, and is the product visible by 2 s?
2. Is any frame still for 2 s+? Add drift or cut.
3. Can every UI text be read on a phone? Crop/punch in.
4. One accent, one font, one emphasis device?
5. Is every proof animated?
6. Is it under 75 s with one CTA?
7. −14 LUFS?
