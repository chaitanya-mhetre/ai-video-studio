# Expert guidance: premium product / SaaS / app intro videos (30–90 s)

Compiled 2026-10-25. Rules for this file: every point comes from a recognised, attributable source that was opened
and read before it was written down. Wording is paraphrased; quotes are short. "n.d." means the page shows no
publication date (it was read on 2026-10-25). Points marked **[not verified]** could not be opened (403/429/timeout).
Treat those as leads, not facts.

---

## 1. Premium vs "AI / template / cheap": colour, light, type, space

- **Use colour only where it means something.** Apple tells designers to save colour for elements that really need emphasis, such as status or primary actions, and not to tint the backgrounds of several controls. In video: one accent, only on the thing the viewer should look at right now. [source: Apple, HIG "Color", https://developer.apple.com/design/human-interface-guidelines/color, change log 2025-12-16]
- **One colour = one meaning, for the whole film.** "Avoid using the same color to mean different things." If the accent marks "the product's answer", don't reuse it for decoration. [source: Apple, HIG "Color", same URL, 2025-12-16]
- **Use colour sparingly on glass.** Apple's own Liquid Glass guidance says to apply colour sparingly to the glass material and to text or symbols on it. If you use translucent panels at all, keep them neutral. [source: Apple, HIG "Color", same URL, 2025-12-16]
- **Calm the chrome so the content wins.** For its 2026 refresh, Linear dimmed the sidebar, shrank icons and used fewer of them, removed coloured icon backgrounds, softened divider lines, and moved its neutrals from a saturated blue towards a less saturated grey. Their rule: "Don't compete for attention you haven't earned." In video: plain, low-contrast surroundings, and contrast only on the hero. [source: Linear (Charlie Aufmann, Maxime Heckel), "A calmer interface for a product in motion", https://linear.app/now/behind-the-latest-design-refresh, 2026-03-12]
- **Structure should be "felt not seen".** Linear softened separators and borders because they had multiplied "without clear reason". Fewer outlines, fewer boxes, more space. [source: Linear, same post, 2026-03-12]
- **Few typefaces.** Apple: "Minimize the number of typefaces you use." Mixing many makes a design feel inconsistent or poorly designed. Use one family; build hierarchy with weight, size and colour. [source: Apple, HIG "Typography", https://developer.apple.com/design/human-interface-guidelines/typography, 2025-12-16]
- **Avoid light weights.** Apple advises avoiding Ultralight, Thin and Light, which are hard to read at small sizes. On video, where compression softens edges further, use Regular to Bold. [source: Apple, HIG "Typography", same URL, 2025-12-16]
- **Don't let colour carry information alone.** Apple warns against using colour as the only way to show state or meaning. Pair the accent with motion, position or a label. [source: Apple, HIG "Color", 2025-12-16]
- **Production polish is expected.** Google Play asks for high polish: smooth pacing, transitions, effects, audio and text overlays. [source: Google, Play Console Help "Add preview assets", https://support.google.com/googleplay/android-developer/answer/9866151, n.d.]
- *Gap:* no source I opened gives numbers for glows, shadows or background blur. Everything sourced here points towards restraint, not decorative light.

## 2. Motion principles: easing, timing, spacing, readability, camera

- **Everything eases; linear motion looks artificial.** Issara Willenskomer (UX in Motion) argues that of Disney's 12 principles, slow-in/slow-out is the one that always applies to interface motion. Staging becomes layout, and most of the others transfer poorly. [source: Adobe Blog (Sheena Lyonnais), "Redesigning the 12 Principles of Animation for Motion Design", https://blog.adobe.com/en/publish/2016/11/08/redesigning-the-12-principles-of-animation-for-motion-design, 2016-11-08]. The principles themselves come from Frank Thomas & Ollie Johnston, *The Illusion of Life: Disney Animation* (1981).
- **Shape the curve, don't stop at a preset.** In School of Motion's graph-editor lesson, Joey Korenman calls two-keyframe linear motion "kind of stiff". The steepness of the value curve is the speed. Pull the Bezier handles for a fast start and a long settle ("pop") instead of a symmetrical ease. [source: School of Motion (Joey Korenman), "Intro to the Graph Editor in After Effects", https://schoolofmotion.com/blog/intro-to-the-graph-editor-in-after-effects, n.d.]
- **Enter = decelerate, exit = accelerate.** Material 3 tokens: standard `cubic-bezier(0.2,0,0,1)`; standard decelerate (enter) `(0,0,0,1)`; standard accelerate (exit) `(0.3,0,1,1)`; emphasized decelerate `(0.05,0.7,0.1,1)`; emphasized accelerate `(0.3,0,0.8,0.15)`. [source: Google / Material Components for Android, "Motion" theming doc, https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md, n.d.]
- **Duration grows with distance and area.** Material's tokens run 50–1000 ms (short 50–200, medium 250–400, long 450–600, extra-long 700–1000) and scale up as the area or travel grows. At 30 fps that is about 2–30 frames. [source: Material Components Android "Motion", same URL]
- **Two motion registers: productive and expressive.** IBM Carbon's productive motion stays "subtle and out of the way". Expressive motion is "enthusiastic, vibrant" and kept for significant moments. Curves: productive standard `(0.2,0,0.38,0.9)`, expressive standard `(0.4,0.14,0.3,1)`, entrance `(0,0,0.38,0.9)` / `(0,0,0.3,1)`, exit `(0.2,0,1,0.9)` / `(0.4,0.14,1,1)`. Durations: 70, 110, 150, 240, 400, 700 ms. In a film: productive for UI state changes, expressive only for the one or two hero beats. [source: IBM, Carbon Design System "Motion", https://carbondesignsystem.com/elements/motion/overview/, n.d.]
- **The best motion often goes unnoticed.** Carbon: if average viewers keep noticing the motion, reduce or remove it. Apple: add motion "purposefully", not "for the sake of adding motion". Gratuitous motion distracts and can cause discomfort. [source: IBM Carbon, as above; Apple, HIG "Motion", https://developer.apple.com/design/human-interface-guidelines/motion, change log 2025-09-09]
- **Brief and precise feedback.** Apple asks for "brevity and precision" in feedback animation. Emil Kowalski (design engineer; author of Sonner and Vaul) recommends ease-out and, for UI feedback, usually under 300 ms. Use these as the speed for UI reactions inside the video, such as button presses and panels opening. They do not set how long a shot lasts. [source: Apple HIG "Motion", 2025-09-09; Emil Kowalski, "Great animations", https://emilkowal.ski/ui/great-animations, n.d.]
- **Springs: damping removes bounce.** Remotion's `spring()` defaults to mass 1, damping 10, stiffness 100. Remotion says to raise damping to remove the default bounce, and `durationInFrames` stretches the spring to an exact length. [source: Remotion docs, "spring()", https://www.remotion.dev/docs/spring, n.d.]
- **How long to hold readable text.** Netflix's subtitle standard sets a reading speed of 20 characters/second for adult programmes (17 for children), max 42 characters per line, 2 lines. As a rule: hold time in seconds ≥ characters ÷ 17–20, plus time for the eye to find the text. Apple and Google both ask for overlay copy that is legible and stays on screen long enough to read. [source: Netflix Partner Help, "English (USA) Timed Text Style Guide", https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977, updated 2025-12-19; Apple, "App previews", https://developer.apple.com/app-store/app-previews/, n.d.; Google Play help, n.d.]
- **Cut for emotion first.** Walter Murch's "Rule of Six" ranks the reasons for a cut: emotion, story, rhythm, eye-trace, 2D plane of the screen, 3D space. Emotion carries 51%, more than the other five combined. When a cut can't satisfy all six, give up criteria from the bottom of the list. [source: No Film School (V Renée), "6 'Rules' for Good Cutting According to … Walter Murch", https://nofilmschool.com/2016/11/6-rules-good-cutting-according-oscar-winning-editor-walter-murch, 2016-12-01; originally W. Murch, *In the Blink of an Eye*]
- **Transitions must not imply features.** Apple recommends simple transitions such as dissolves and fades, and none that suggest functionality the app doesn't have. [source: Apple, "App previews", n.d.]
- *Gap:* none of the opened sources gives numbers for camera drift or punch-in on UI captures.

## 3. Using real UI captures well

- **Only real in-app footage in store previews.** Apple: "Stay within the app." Previews use footage captured on the device. Google: at least 80% of the video should show the real user experience, with few title cards, logos or cutscenes. [source: Apple, "App previews", n.d.; Google Play help, n.d.]
- **Capture at native resolution.** Apple recommends "capturing the native UI resolution rather than zooming in". For a marketing film, capture at the largest native size you can, so later crops and punch-ins stay sharp. Don't upscale small captures. [source: Apple, "App previews", n.d.]
- **No filmed hands; graphic touch indicators are fine.** Apple: don't film people using the device (over-the-shoulder shots, fingers tapping). Graphic aids such as touch hotspots are allowed to show how an interaction works. Google likewise: don't show fingers tapping unless the use happens off the device. So use a drawn cursor or tap ring, never real hands. [source: Apple, "App previews", n.d.; Google Play help, n.d.]
- **Products shown in use outperform.** Wistia reports TikTok research in which ads showing products in use gained +25% recall and +65% brand affinity over other product videos. [source: Wistia (Sam Balter), "Top 5 Insights from Wistia's 2024 State of Video Report", https://wistia.com/learn/marketing/insights-state-of-video-report, 2024-04-15]
- **No timely or price claims baked into footage.** Apple: no seasonal references or prices. Google: avoid time-sensitive content and performance or ranking claims. [source: Apple, "App previews"; Google Play help]
- **Render captures frame-accurately.** Remotion's `<OffthreadVideo>` pulls the exact frame with FFmpeg. Leave `toneMapped` on (the default) so colours aren't washed out, and set `transparent` only when you need alpha, because it is slower. Remotion now points new work to `<Video>` from `@remotion/media`. [source: Remotion docs, "<OffthreadVideo>", https://www.remotion.dev/docs/offthreadvideo, n.d.]
- *Gap:* no recognised source I opened gives cursor size or speed numbers.

## 4. Story, script structure and length (with data)

- **Under 60 s for awareness; key point early.** Wistia (13M+ videos, 2026 State of Video): videos under a minute average 52% engagement (product videos 50%). Recommended lengths: <1 min for awareness/social, 1–5 min for education and demos. [source: Wistia (Ezra Fishman, Chiara Hoogervorst), "Optimal video length", https://wistia.com/blog/optimal-video-length, 2025-07-01]
- **Completion falls with every extra minute.** Vidyard 2025 benchmark (943,305 videos made in 2024): 65% of viewers finish videos under 1 minute and 20% finish videos over 20 minutes. Engagement drops at "every runtime milestone" and is highest in the first quarter. [source: Vidyard, "2025 Video in Business Benchmark Report", https://www.vidyard.com/business-video-benchmarks/, 2025]
- **Engagement is flat from 1 to 5 minutes.** Wistia 2024: engagement barely changes between 1 and 5 minutes, then drops past 5. For under-5-minute videos, put the CTA at the end. So 60–90 s costs little if every beat earns its place. [source: Wistia, 2024 State of Video insights, 2024-04-15]
- **Show the real product within the first seconds.** Google Play: show the actual app experience as early as possible, within the first 10 seconds. Only the first 30 seconds autoplay, muted. Apple: tell "a cohesive story". The first preview is the overview, and each extra preview should show something new. [source: Google Play help; Apple, "App previews"]
- **Write for the ear.** Descript: "Write like you talk", and read every sentence aloud. If you wouldn't say it in conversation, rewrite it. [source: Descript (Brandon Copple), "Voiceovers in 2026: how to record & sound like a pro", https://www.descript.com/blog/article/how-to-make-a-voiceover-video, updated 2026-07-29]
- **Plan for muted playback.** Store previews autoplay muted, so on-screen copy must carry the story without the VO. Google also asks for captions. Wistia reports TikTok research in which captions raised recall by 58%. [source: Apple "App previews"; Google Play help; Wistia 2024 insights]
- **Short-form video is where marketers report ROI.** HubSpot's 2026 State of Marketing: about 49% of marketers say short-form video gives the highest ROI of any format. [source: HubSpot, "Marketing statistics", https://www.hubspot.com/marketing-statistics, 2026 — figure seen in HubSpot's own pages via search; the primary report was not opened, **[partially verified]**]

## 5. Voiceover, music and sound

### 5a. Voiceover
- **Pace: about 150–160 wpm** for commercial and explainer VO, which is quick enough to hold interest and slow enough to follow. A 60 s film is therefore about 150 words, before pauses. [source: Descript, as above, 2026-07-29]
- **Recording:** cardioid mic, pop filter, a soft-furnished room (a closet full of clothes works), electronics off. Get close to the mic, keep levels around −16 dB, and record a few seconds of room tone for noise reduction. [source: Descript, as above]
- **Quality bar from Apple:** use high-quality audio equipment and record without background noise. A professional voice actor is optional. [source: Apple, "App previews", n.d.]
- **Processing chain:**
  - High-pass to remove rumble below about 80–100 Hz. [source: iZotope, "How to EQ vocals", https://www.izotope.com/community/blog/how-to-eq-vocals — seen via search only, **[not verified]**]
  - Compress dialogue gently, no more than 6 dB of gain reduction. [source: iZotope (Team iZotope), "Mixing Audio for Video, Part 4: Mixing Techniques", https://www.izotope.com/community/blog/mixing-audio-for-video-part-4-mixing-techniques, 2018-10-22]
  - Use clip gain to lift phrase endings that trail off, rather than heavier compression. [source: same]
  - Limit buses lightly, about 2 dB of reduction at most. [source: same]
  - Deliver 24-bit / 48 kHz. [source: same]
- *Gap:* pronunciation and TTS-specific guidance could not be verified from a recognised source. NPR Training's "writing for the ear" pages timed out.

### 5b. Music
- **One score for the whole piece.** Apple suggests "a single musical score or soundtrack" throughout a preview, for continuity. [source: Apple, "App previews"]
- **Carve space for the voice instead of only riding the fader.** iZotope:
  - Cut the music's 1–4 kHz band, where speech intelligibility lives.
  - Or put a multiband compressor on the music's 1.5–4 kHz band, sidechained from the dialogue bus, so the music dips only while someone speaks.
  [source: iZotope, "Mixing Audio for Video, Part 4", 2018-10-22]
- **Ducking controls:** Adobe Premiere's Auto Ducking exposes Sensitivity, Duck Amount, Fade Duration and Fade Position. Use slower fades under voiceover and faster ones for fast speech over fast music. Ducking works only on clips tagged Music or Ambience. [source: Adobe Help, "Automatically duck audio in Premiere", https://helpx.adobe.com/premiere/desktop/add-audio-effects/adjust-volume-and-levels/automatically-duck-audio.html — page returned 403; wording seen via search snippets, **[not verified]**]
- **Ducking in Remotion:** the `volume` prop takes a number from 0 to 1, or a per-frame value from `interpolate()`. Clamp it, because values below 0 are not allowed. [source: Remotion docs, "Changing volume", https://www.remotion.dev/docs/audio/volume, n.d.]
- *Gaps:*
  - No recognised source I opened gives a fixed duck depth in dB. Set it by ear against intelligibility, then check the integrated loudness.
  - Cutting music on downbeats is standard editing craft, but I didn't confirm it from a citable source.
- **Licensing:** Apple requires rights to all music "for your marketing use in all territories". Google warns that turning off monetisation may not be enough if the video uses copyrighted content. [source: Apple "App previews"; Google Play help]

### 5c. SFX
- **UI sounds only where they reinforce function.** Apple allows UI or gameplay sound effects to reinforce what the app does. Apple and Carbon both say motion and feedback should be purposeful, not decorative. Apply the same rule to sound: a click on a real click, nothing on every cut. [source: Apple, "App previews"; Apple HIG "Motion"; IBM Carbon "Motion"]
- **Sound helps on social.** Google says sound such as music, voiceover or both "has been shown to increase conversions by over 20%" for Shorts ads. [source: Google Ads Help, "YouTube Shorts ads: Asset specs and best practices", https://support.google.com/google-ads/answer/16041697, n.d.]

### 5d. Loudness / mastering targets (official documents)
| Target | Value | Source |
|---|---|---|
| EBU R128 (EU broadcast) | −23.0 LUFS, ±0.5 LU (±1.0 LU live); true peak ≤ −1 dBTP | EBU, R 128-2023 (v5.0), https://tech.ebu.ch/publications/r128, Nov 2023 |
| ATSC A/85 (US broadcast, CALM Act) | −24 LKFS, about ±2 dB measurement tolerance (don't aim at its edges); true peak below −2 dBTP | ATSC, A/85:2026-07, https://www.atsc.org/wp-content/uploads/2026/07/A85-2026-07.pdf, Jul 2026 |
| AES TD1008 (streaming / on-demand distribution) | speech −18 LUFS; music −16 LUFS (album loudest track about −14) | Ian Shepherd (Production Advice), "TD1008", https://productionadvice.co.uk/td1008/, 2021-10-01. The AES PDF itself was not reachable, **[secondary]** |
| Spotify | master at −14 LUFS integrated; true peak below −1 dBTP (below −2 dBTP if the master is louder than −14) | Spotify for Artists, "Loudness normalization", https://support.spotify.com/us/artists/article/loudness-normalization/, n.d. |
| YouTube | YouTube publishes no LUFS figure. Its help page describes "Stable volume" (on by default), which evens out quiet and loud passages. Mastering engineer Ian Shepherd measures YouTube's reference at −14 LUFS (since 2019), with louder content turned down | YouTube Help, "Control video volume", https://support.google.com/youtube/answer/14106294, n.d.; Production Advice, https://productionadvice.co.uk/youtube-loudness/, 2015 + later update |
| Instagram / Meta | No official loudness target found | — |
| YouTube upload | AAC-LC or Opus, 48 kHz, stereo 384 kbps; H.264 High Profile, BT.709; 1080p 8 Mbps (30 fps) / 12 Mbps (60 fps) | YouTube Help, "Recommended upload encoding settings", https://support.google.com/youtube/answer/1722171, n.d. |

Practical takeaway: a web or social master at about −14 LUFS integrated with true peak ≤ −1 dBTP fits Spotify and the
measured YouTube reference, and gets turned down rather than up. Make separate −23 / −24 masters for broadcast.

### 5e. Asset sources and licence terms (checked on each source's own licence page where reachable)
| Source | Cost | Commercial use | Attribution | Key conditions | Verified |
|---|---|---|---|---|---|
| YouTube Audio Library | free | yes, on YouTube; listed as monetisable | Standard licence: none. Creative Commons tracks: must credit the artist in the video description | Won't be Content-ID-claimed. The page doesn't address use outside YouTube, so assume YouTube only | yes — https://support.google.com/youtube/answer/3376882 |
| Pixabay (music/SFX) | free | yes, inside a larger work | not required ("appreciated") | No standalone resale or redistribution unless substantially transformed. No use as a trademark. Third-party rights may apply. The page doesn't mention Content ID | yes — https://pixabay.com/service/license-summary/ |
| Mixkit Stock Music Free License | free | yes: web, social, podcasts, online ads, YouTube | not stated on the licence page | Not for TV/radio broadcast, CDs/DVDs or video games. No remixing into music-only tracks. No registering with a rights-management service. YouTube claims go to team@mixkit.co | yes — https://mixkit.co/license/modal/musicFree/ |
| Mixkit Sound Effects Free License | free | yes, including broadcast and games | not stated | Must sit inside a larger end product. No standalone redistribution or use in templates | yes — https://mixkit.co/license/modal/sfxFree/ |
| Freesound | free | CC0 and CC BY: yes. CC BY-NC: no | CC0: none (but don't claim authorship). CC BY / BY-NC: credit title, author, link and licence | Check the licence of each sound | yes — https://freesound.org/help/faq/ |
| Uppbeat free tier | free (3 downloads, +1/month) | reportedly limited for free users; paid tiers for client/ads work | free tier reportedly needs an Uppbeat credit | — | **[not verified]** (uppbeat.io returned 429) |
| Epidemic Sound (Pro plan) | paid | yes: online, client work (sublicensing), digital ads; not cinema/TV | not stated | Videos published during the subscription stay cleared "forever". Anything published after it ends isn't. Monetisation is limited to 3 channels per platform. Big corporations need an enterprise plan | yes — https://www.epidemicsound.com/our-plans/pro-plan/ |
| Artlist | paid | yes, per plan | — | Projects published during the subscription reportedly stay covered after it ends | **[not verified]** (artlist.io returned 403) |
| Musicbed | paid | per licence, for "a single audiovisual Project" | credit required as given in the License Details | Paid-media rights aren't perpetual unless stated. 14-day cancellation window. Archival "in-context" rights only, no reuse in new campaigns | yes — https://www.musicbed.com/license-terms (updated 2025-08-13) |

## 6. Platform specs

**Apple App Store app previews** [source: Apple, "App preview specifications", https://developer.apple.com/help/app-store-connect/reference/app-preview-specifications, n.d.; "App previews", n.d.]
- 15–30 s. Up to 3 per device size and language. Max 500 MB. Max 30 fps.
- H.264 at 10–12 Mbps (.mov/.m4v/.mp4) or ProRes 422 HQ.
- Stereo AAC 256 kbps, 44.1 or 48 kHz.
- iPhone (Face ID): 886×1920 / 1920×886. iPhone 5.5": 1080×1920. iPad 13"/11": 1200×1600. Mac / Apple TV: 1920×1080.
- Default poster frame at 5 s. Pick a strong one, because it shows whenever autoplay is off.
- Autoplays muted on the product page and in search results.

**Google Play preview video** [source: Google Play Console Help, https://support.google.com/googleplay/android-developer/answer/9866151, n.d.]
- YouTube URL: public or unlisted, monetisation off, not age-restricted, embeddable.
- Only the first 30 s autoplay, muted. Show the real app within 10 s. At least 80% real UX.
- Landscape or portrait, with no black side bars. Captions recommended.
- No CTAs or ranking claims in overlays. Localise.
- The feature graphic (1024×500) is the video's cover.

**Vertical social**
- Meta Reels: 9:16, 1440×2560. Keep about 14% top, 35% bottom and 6% each side free of text, logos and key creative. This figure is stated for Reels image ads; use it as the safe zone for Reels video too. [source: Meta, "Instagram Reels ad specs", https://www.facebook.com/business/ads-guide/update/image/instagram-reels, n.d.]
- YouTube Shorts ads:
  - Vertical 9:16 recommended. Horizontal assets get blurred top and bottom bars.
  - Only the first 60 s play in the Shorts feed. Under 60 s recommended; 10–30 s for action-oriented ads.
  - The right side holds the like, comment and share buttons.
  - Google publishes no numeric safe zone on that page.
  [source: Google Ads Help, https://support.google.com/google-ads/answer/16041697, n.d.]
- TikTok official safe-zone page: **[not verified]** (connection refused).

---

## Conflicts with references/motion-playbook.md

The playbook comes from a frame study of 112 reference videos, so it describes what is common. The sources above
describe what the platform and design authorities recommend. Where they disagree, prefer the expert side for a
premium, non-AI look, and keep playbook techniques as optional seasoning.

1. **Glow world on every film (playbook rules 0.1, §1) vs restraint.** Apple wants colour reserved for elements that need emphasis. Linear removed decoration and muted its colours so content wins. Carbon: motion that viewers notice often should be reduced. **Prefer:** a quiet, near-flat tinted or neutral background with at most one soft, static light source. Drop the drifting blobs, ghost type and dot fields by default; use them for one act change at most.
2. **Glass frames as "the AI-product signature" (§2) vs Apple's "use color sparingly, especially on glass".** Glass with a white edge and tinted shadow is exactly the look that now reads as templated. **Prefer:** a plain card or a bare UI with a single neutral shadow. Use glass only when the product's own UI is glass.
3. **"Never a still frame": drift on every hold (rule 0.2, §7) vs "unobtrusive" motion and the reading-time math.** Netflix's 17–20 cps means dense UI needs real reading time. Apple and Carbon say motion shouldn't call attention to itself. **Prefer:** holds where the UI is still or barely moving (≤1–2% scale). Fix the "static" problem by cropping to the part that matters, not by adding drift.
4. **Crop + punch-in at 1.5–2.5× (§2) vs Apple's "capture native UI resolution rather than zooming".** Apple's rule is for App Store previews, where it is binding. **Prefer:** for store previews, native and unzoomed. For marketing films, punch in only from captures recorded at 2× or higher, so text stays sharp. Never upscale.
5. **Rebuilt UI cards (rule 0.3) vs "Stay within the app" and Google's 80% real-UX rule.** Rebuilt or mock UI is banned in store previews and risks the "fake UI" look elsewhere. **Prefer:** real captures, cropped. Rebuild only to simplify a real screen faithfully, and never in store previews.
6. **3D tilt 10–25°, isometric grids, fly-ins (§2, §7) vs Apple's "straightforward transitions, like dissolves and fades" that don't imply missing functionality.** **Prefer:** flat or barely tilted (≤5–8°) UI. Use cuts, dissolves and one-element match transitions. Save zoom-throughs and irises for one hero moment.
7. **Word-by-word blur-in text, scramble, echo stacks, fast word swaps (§4) vs Apple's single typeface, legible weights and copy held long enough to read.** Per-word blur on every line is a common template tell. **Prefer:** whole lines appear as one unit (fade plus 8–12 px rise, Material/Carbon entrance curve, about 250–400 ms). Hold for characters ÷ 17 seconds or longer. One emphasis device per film, as the playbook itself already says.
8. **Spring overshoot on chips (damping ~14) and cursor squash (§2, §5) vs ease-out with no bounce for UI.** Remotion's default spring bounces. **Prefer:** high damping or `overshootClamping`, and Material/Carbon decelerate curves for entrances. Allow a small overshoot on one hero element at most.
9. **Big 2–3× cursor with ripple and glow (§5) vs Apple's "touch hotspots" only where interaction needs explaining, and no filmed fingers.** **Prefer:** a normal-size cursor or a subtle tap ring, shown only when it explains an action. No glow.
10. **Length "30–75 s beats 90 s+" (rule 0.10).** This roughly agrees with Vidyard (65% finish under 1 min) and Wistia (52% engagement under 1 min). But Wistia finds engagement flat from 1 to 5 minutes, so 75–90 s is not a hard penalty. **Prefer:** under 60 s for social, store and awareness; up to about 90 s for a site explainer. Store previews: 15–30 s (Apple) and the first 30 s (Google).
11. **Hook by 2 s (rule 0.9).** This is stricter than Google's "within 10 seconds", and it is consistent with Vidyard's finding that engagement is highest in the first quarter. **Keep** the playbook rule: it is stricter and doesn't conflict.
12. **Loudness "master to −14 LUFS" (rule 0.10).** This agrees with Spotify and the measured YouTube reference. **Add:** true peak ≤ −1 dBTP (≤ −2 dBTP if hot), and −23 LUFS (EBU) / −24 LKFS (ATSC) deliverables for broadcast. AES suggests −18 LUFS for speech-led streaming.
13. **Agreements worth keeping:** one accent, one font family, one emphasis device (playbook §4 matches Apple HIG); avoid clichés and repeated effects (§10 matches Carbon "unobtrusive"); real product early (§8 matches Apple and Google); one CTA at the end (matches Wistia for videos under 5 min).
