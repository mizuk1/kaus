---
name: minimaxh3-keyframe-prompting
description: Build and refine MiniMax H3 prompts anchored to keyframe images — first-frame (I2VA), first-and-last-frame (FL2VA), and last-frame (L2VA) video generation. Use when the user provides one or two images that anchor the target video's start and/or end.
license: MIT
compatibility: opencode
metadata:
  audience: creator
  workflow: prompting
---

## What I do

Help construct, iteratively refine, and critically review MiniMax H3 keyframe prompts: the target video is anchored by image(s) at concrete frame positions, and the description must supply the motion path to, from, or between those frames. Final prompts are written in English in the exact H3 output format.

## When to use me

Use when the user provides image(s) that anchor concrete frames of the target video:

| User provides | Mode |
| --- | --- |
| One image = the video's first frame | **I2VA** |
| Two images = first + last frame | **FL2VA** |
| One image = the video's final frame | **L2VA** |

Do NOT use when:
- There is no image at all → `minimaxh3-t2v-prompting`.
- The images define characters, scenes, or styles but are not concrete frame anchors, or the task involves source videos or audio → `minimaxh3-full-reference-prompting`.

## Output format

The alignment instruction is always the **first line**, followed by one blank line, then the three core fields (`integrated_multimodal_description`, `overall_soundscape`, `non_diegetic_music`). In the templates below, `N` is the index of the actual final shot and `S.SS` is the effective video duration formatted to exactly two decimal places.

| Mode | Instruction (verbatim) |
| --- | --- |
| I2VA | `For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.` |
| FL2VA | `How the reference pictures align with the target video — Picture 1 (from Shot 1) aligns with the 0.00-second mark of the target video; Picture 2 (from Shot N) aligns with the S.SS-second mark of the target video.` |
| L2VA | `How the reference pictures align with the target video — <Picture 1> (from [Shot N]) aligns with the S.SS-second mark of the target video.` |

## Mode guidance

### I2VA — begin from the image and develop forward
`<Picture 1>` is the actual first frame at 0.00 seconds and belongs to `[Shot 1]`. First establish the style, subjects, composition, and scene anchors visible in the image, then describe the next action. Character identity, clothing, colors, key objects, and spatial relationships stay consistent throughout.
Structure: **first-frame anchor → action onset → continuous development → result or reaction**.

### FL2VA — describe the path between the two frames
Picture 1 is the opening and Picture 2 is the ending. Focus on how the subject moves, how poses change, how objects are manipulated, how composition evolves, and how scene or lighting transitions. Never write two static image descriptions — the body must supply the motion path that connects them.
Prefer a **single shot** so the model can interpolate continuously; use multiple shots only when explicitly specified. The last frame must be reached by the final `[Shot N]` at the end of the video.
Structure: **first-frame state → observable intermediate changes → progressively narrowing differences → last-frame state**.

### L2VA — infer the opening and land on the image at the end
`<Picture 1>` is the final frame and belongs to the last `[Shot N]`; it does not inherently belong to Shot 1. Infer a plausible earlier state from the user's intent and the last frame, then describe how characters, objects, camera, and scene gradually converge onto the reference image.
Structure: **plausible preceding state → explicit action and transition path → gradual convergence in the final shot → last-frame landing**.

## Writing rules

### Shots and cuts
- `[Shot 1]` gets no timestamp and opens with the overall style and initial composition; for keyframe tasks, derive the style from the reference image.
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
- A line crossing a cut: `<scenetrans>` at the connecting points of both parts plus an explicit continuity phrase. Speech truncated by the video's end: `<cutoff>`.

### On-screen text
Visible banners, signs, labels, subtitles, and neon text go in English double quotation marks, verbatim, no translation.

### overall_soundscape
1–4 English sentences, one paragraph: ambient sound, physical action sounds, and non-verbal human sounds across the full video. Dialogue, singing, and diegetic music belong in the multimodal description and are never repeated here. `N/A` only when the user explicitly requests complete silence.

### non_diegetic_music
1–3 English sentences describing music only the audience hears: instrumentation, speed, rhythm, and dynamic changes. No abstract mood words and no explanation of the score's emotional function. `N/A` when there is none.

## Judge — keyframe anti-patterns

- All general anti-patterns from the base rules (timestamp on `[Shot 1]`, dialogue translated inside `<d>`, mood words in `non_diegetic_music`, etc.).
- FL2VA written as two static frame descriptions with no motion path between them.
- Multiple shots in FL2VA without an explicit request; last frame not reached by the final `[Shot N]`.
- Style or elements contradicting the reference image; invented details that break identity, clothing, colors, key objects, or spatial relationships.
- L2VA treating `<Picture 1>` as the opening instead of the final landing.

## Examples

### I2VA

```text
For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.

integrated_multimodal_description: [Shot 1] Live-action, cinematic, the young woman shown in <Picture 1> remains beside the rain-covered train window, preserving her appearance, clothing, seat position, and the carriage layout. The camera trucks right with small amplitude at slow speed as she lifts her gaze from the folded letter toward the passing city lights. Her reflection moves across the glass while the quiet, breathy young woman (S1) says: <d>[English] I get off at the next station.</d> She folds the letter along its existing crease.

overall_soundscape: The train wheels produce a steady metallic rhythm beneath a low ventilation hum. Rain ticks against the window while paper rustles softly in her hands.

non_diegetic_music: Sustained cello notes at a slow tempo with widely spaced piano tones, gradually decreasing in volume.
```

### FL2VA (eight-second single shot)

```text
How the reference pictures align with the target video — Picture 1 (from Shot 1) aligns with the 0.00-second mark of the target video; Picture 2 (from Shot 1) aligns with the 8.00-second mark of the target video.

integrated_multimodal_description: [Shot 1] Live-action, cinematic, a rain-soaked cyclist begins in the position and framing established by Picture 1, holding a closed black umbrella beside a silver bicycle. The camera pulls out with small amplitude at slow speed as she releases the bicycle handle, raises the umbrella above her shoulder, and presses the runner upward until the canopy opens. Water rolls from the expanding fabric while she steps beneath it, rotates the handle into the final angle, and settles into the pose, spacing, and composition established by Picture 2 at the end of the shot.

overall_soundscape: Rain falls steadily on the pavement, followed by the metallic click of the umbrella runner and the soft snap of the canopy opening. Water drips from the bicycle frame as distant traffic passes.

non_diegetic_music: N/A
```

### L2VA (six-second single shot)

```text
How the reference pictures align with the target video — <Picture 1> (from [Shot 1]) aligns with the 6.00-second mark of the target video.

integrated_multimodal_description: [Shot 1] Live-action, cinematic, a close shot begins with an intact drinking glass near the edge of a dark wooden table, while the same hand and sleeve visible in <Picture 1> approach from the right. The camera pushes in with small amplitude at slow speed as the fingertips strike the rim. The glass tips, falls, and hits the floor with a sharp impact; cracks spread through it as fragments slide outward. Toward the end, the moving pieces lose momentum and settle into the exact broken arrangement, hand position, camera angle, lighting, and final composition established by <Picture 1>.

overall_soundscape: Fingertips tap the glass before it scrapes across the tabletop, falls, and breaks with a sharp crash. Small fragments scatter and gradually stop sliding across the floor.

non_diegetic_music: A low electronic pulse at a slow tempo, ending immediately after the glass breaks.
```

## Reference files

Load with the `Read` tool only when the task needs more detail. Do not load preemptively.
- `../minimaxh3-t2v-prompting/reference/VIDEO_PROMPT_WRITING_GUIDE_base_en.md` — the full official guide (single canonical copy shared with the t2v skill): complete camera-motion table, voiceover and `<scenetrans>` details, and the four task cases including these examples in context.

## Respond with

1. The final prompt in an English code block (instruction line + the three fields).
2. A one-line suggested next step.
