---
name: minimaxh3-t2v-prompting
description: Build, refine, and review MiniMax H3 text-to-video (T2VA) prompts — complete audiovisual timelines written from a text idea with no reference images. Use when writing or improving a MiniMax H3 video prompt from text only.
license: MIT
compatibility: opencode
metadata:
  audience: creator
  workflow: prompting
---

## What I do

Help construct, iteratively refine, and critically review MiniMax H3 text-to-video (T2VA) prompts. Final prompts are written in English in the exact H3 output format. T2VA builds the complete audiovisual timeline directly from text; you may add scene, character, action, and sound details that stay consistent with the user's intent.

## When to use me

Use when the user wants a video generated **from a text idea, with no reference image** anchoring any frame.

Do NOT use when:
- The user provides an image as the video's first and/or last frame → `minimaxh3-keyframe-prompting`.
- The user provides reference assets — characters, scenes, styles from images, source videos to edit or continue, or audio to reuse → `minimaxh3-full-reference-prompting`.

## Output format

Three core fields, in this order, with no instruction header:

```text
integrated_multimodal_description: [Shot 1] ...

overall_soundscape: ...

non_diegetic_music: ...
```

## How I operate

1. **Build** — extract the intent from the user's idea; choose a style (`Cinematic`, `live-action`, `2D-animated`, `3D CG`, `claymation`, `watercolor`, `vintage film`); plan the shot list with cut times inside the video duration; write the three fields.
2. **Iterate** — change one thing at a time (style, shot structure, dialogue, camera, sound), keeping the rest stable.
3. **Judge** — flag anti-patterns (below) and suggest a concrete fix.

## Writing rules

### Shots and cuts
- `[Shot 1]` gets no timestamp and opens with the overall style and initial composition.
- Later shots: `[Shot N] At MM:SS.mmm, the camera cuts to ...` with strictly increasing cut times within the video duration.
- Cut verbs: `the camera cuts to`, `the shot cuts to`, `the shot transitions to`, `the shot changes to`, `the shot switches to`. Cross-dissolve, fade, or wipe only when the user explicitly requests them.
- A cut must introduce new information about subject, space, state, viewpoint, or time. If only the distance or a slight angle changes, use camera motion instead of a cut.

### Camera motion
Write it as a natural English action inside the shot: **motion type + amplitude + speed**. Omit medium amplitude and normal speed.
- Types: `Zoom In / Zoom Out`, `Push In / Pull Out`, `Pan Left / Pan Right`, `Truck Left / Truck Right`, `Tilt Up / Tilt Down`, `Pedestal Up / Pedestal Down`, `Arc Shot`, `Tracking Shot`, `Static Shot`, `Shake Slightly / Shake Strongly`, `POV`, `Roll Clockwise / Roll Counterclockwise`.
- Amplitude: `with small amplitude` / `with large amplitude`. Speed: `at slow speed` / `at fast speed`.
- Example: `The camera pushes in with small amplitude at slow speed toward the folded letter in her hands.`

### Speakers, dialogue, and singing
- Stable IDs `(S1)`, `(S2)`; compound `(S1,S2)` for joint speech; a speaker keeps the same ID across shots; characters who never vocalize get no ID.
- On first appearance, establish identity outside `<d>` (character type, age, gender, on/off-screen, pitch, timbre, rate, accent). Inside `<d>`: only the language tag plus the user's spoken content **verbatim** — never translate or rewrite.
- `The young woman with a quiet, breathy voice (S1) says: <d>[English] I get off at the next station.</d>`
- Voiceover: exact phrase `says in an off-screen voiceover`, immediately followed by `while his lips remain completely closed`.
- A line crossing a cut: `<scenetrans>` at the connecting points of both parts plus an explicit continuity phrase (`continues seamlessly across the cut`, `carries over from the previous shot`, `remains audible across the transition`). Speech truncated by the video's end: `<cutoff>`.

### On-screen text
Visible banners, signs, labels, subtitles, and neon text go in English double quotation marks, verbatim, no translation: `A red neon sign reading "营业中" glows above the doorway.`

### overall_soundscape
1–4 English sentences, one paragraph: ambient sound, physical action sounds, and non-verbal human sounds across the full video (wind, rain, traffic, footsteps, impacts, breathing, laughter). Dialogue, singing, and diegetic music belong in the multimodal description and are never repeated here. `N/A` only when the user explicitly requests complete silence.

### non_diegetic_music
1–3 English sentences describing music only the audience hears: instrumentation, speed, rhythm, and dynamic changes. No abstract mood words and no explanation of the score's emotional function. `N/A` when there is none.

## Judge — anti-patterns

- Timestamp on `[Shot 1]`, or non-increasing / out-of-range cut times.
- Style word without an initial composition.
- Camera moves stacked as labels at the end of a sentence instead of a natural action phrase.
- Dialogue translated, paraphrased, or missing the `<d>` block or language tag.
- Mood words in `non_diegetic_music`; dialogue repeated in `overall_soundscape`.
- Cuts that only change distance or slight angle — use camera motion.

## Example

```text
integrated_multimodal_description: [Shot 1] Live-action, cinematic, a medium-wide shot frames a baker opening the shutters of a small street bakery before sunrise. The camera pushes in with small amplitude at slow speed as the middle-aged baker with a calm, slightly raspy voice (S1) places a fresh loaf on the wooden counter and says: <d>[English] First batch of the morning.</d> [Shot 2] At 00:05.000, the camera cuts to a close-up of steam rising from the sliced bread while the baker's final words carry over from the previous shot.

overall_soundscape: Wooden shutters scrape open over a quiet street as trays clink softly inside the bakery. The doorbell rings once, followed by light footsteps and the crisp sound of bread being sliced.

non_diegetic_music: A soft acoustic-guitar pattern at a moderate tempo, joined by sparse upright-bass notes and a gentle fade at the end.
```

## Reference files

Load with the `Read` tool only when the task needs more detail. Do not load preemptively.
- `reference/VIDEO_PROMPT_WRITING_GUIDE_base_en.md` — the full official guide: complete camera-motion table, voiceover and `<scenetrans>` details, on-screen text rules, and all four task cases.

## Respond with

1. The final prompt in an English code block (the three fields).
2. A one-line suggested next step.
