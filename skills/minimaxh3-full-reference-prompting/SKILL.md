---
name: minimaxh3-full-reference-prompting
description: Build and refine MiniMax H3 full-reference prompts that combine multiple reference assets — characters, scenes, and styles from images, source videos to edit or continue, audio to reuse or reference — using the six-section format with subject, picture, video, and audio labels. Use when the user references existing videos, images, or audio to create a new video.
license: MIT
compatibility: opencode
metadata:
  audience: creator
  workflow: prompting
---

## What I do

Help construct, iteratively refine, and critically review MiniMax H3 full-reference prompts: tasks where referenced content (people, environments, props, source videos, audio tracks) must be tracked and reused in a new target video. Output uses the six-section rewrite format, in English.

## When to use me

Use when the user creates a video that references existing assets:
- Character, scene, clothing, prop, style, action, or storyboard references from images or videos.
- A source video to edit or continue from.
- Audio to copy, or whose timbre, music style, lyrics, or beat should be referenced.
- Any mix of the above where multiple referenced items must be tracked consistently.

Do NOT use when:
- The task is text-only with no references → `minimaxh3-t2v-prompting`.
- A single image serves only as the video's first and/or last frame with no other referenced content → `minimaxh3-keyframe-prompting` (simpler I2VA/FL2VA/L2VA format). Note: `keyframe completion` is still a valid task type here when the image anchor appears alongside other references.

## Output format — six sections in this order

```text
subject_definitions: ...

summary: ...

retention_analysis: ...

detailed_description: ...

overall_soundscape: ...

non_diegetic_music: ...
```

Write all six sections in English. Preserve the original language only for dialogue and lyrics inside `<d>` and for text visibly present in the scene.

## Reference labels (`subject_definitions`)

Four label types; once assigned, a label keeps the same meaning across every section:

| Label | Meaning |
| --- | --- |
| `<Subject N>` | Reusable visible content (people, animals, objects, scenes, clothing, props, effects, styles, actions, expressions, poses) |
| `<Picture N>` | A reference image used as a concrete frame or shot-planning anchor (first frame, keyframe, last frame, storyboard) |
| `<Video N>` | A reference video used as an editing source, continuation starting point, or whole-video temporal structure |
| `<Audio N>` | An audio signal that is copied or referenced |

Rules:
- One line per referenced item: what the label denotes, its reference role, and the main features to follow; name the source asset when provenance matters.
- If an image only defines a character, scene, costume, or style, cite it inside the `<Subject N>` line instead of creating a standalone `<Picture N>`.
- One subject may come from multiple assets: `<Subject 1> is the woman whose appearance comes from <Picture 1> and whose walking motion comes from <Video 1>.`
- `<Video N>` identifies the asset or structural source; reused visible content from a video still belongs under `<Subject N>`.
- `<Video N>` and `<Audio N>` are numbered independently — the same source video may be `<Video 1>` and `<Audio 2>`. A video does not create an `<Audio N>` merely because it contains sound.
- Bind an audio label to a target speaker by reusing that speaker's global ID: `<Audio 1> is the voice-timbre reference for <Subject 1> (S1).`

## `summary`

One short English paragraph starting with a square-bracketed task-type prefix, e.g. `[reference generation + audio reference] ...`. Combine types with ` + `, never repeating one.

| Task type | When to use |
| --- | --- |
| `keyframe completion` | An image serves as a concrete frame anchor (first frame, keyframe, last frame, edited keyframe) |
| `reference generation` | An asset provides guidance for a character, scene, style, action, camera movement, or storyboard — without being a concrete frame or the edited/continued source video |
| `video editing` | An existing source video is directly modified (editing an image or generating between still keyframes does not count) |
| `video continuation` | New content continues, extends, resumes, or transitions from an existing source video |
| `audio reuse` | The same audio signal is reused in full or in part |
| `audio reference` | Only the music style, timbre, dialogue/lyric content, sound texture, beat, or continuity is referenced, not copied |

- Mere presence of video or audio does not create a type; a video contributing only camera movement, cuts, or rhythm is `reference generation`.
- When editing a source video whose original audio stays audible, also use `audio reuse`. When continuing a video without copying the signal, use `audio reference` if the new audio only continues the original track's audible characteristics.
- Use the labels already defined; never introduce new labels in `summary`. For video-editing tasks, begin after the prefix with `The target video is an edited version of <Video 1>.`

## `retention_analysis`

One line per reference label, preserving the meaning from `subject_definitions`.

Visual markers (`<Subject N>`, `<Picture N>`, `<Video N>`): `fully_preserved` · `partially_preserved` · `attribute_transfer` · `weak_reference`.
Audio markers (`<Audio N>`): `fully_copy` (complete signal = complete final audio) · `partially_copy` · `reference` · `weak_reference`.

Entry formats:

```text
<Subject 1> (appears in [Shot 1], [Shot 3]): fully_preserved - ...
<Picture 2> ([Shot 1] first frame): fully_preserved - ...
<Video 1> (cut and pacing structure): weak_reference - ...
<Audio 1>: fully_copy - <Audio 1> is reused 1:1 as the target video's complete final audio track.
```

Choose each marker only within the reference role defined for that label. Do not treat newly added actions, backgrounds, or plot events in the target video as losses of reference fidelity. Never write `(Sx)` in this section.

## `detailed_description`

The main body: visuals, actions, sound, and dialogue shot by shot in target-video playback order, inserting reference labels where they apply. For generation tasks, normally **350–500 English words**; video-editing descriptions scale with source complexity; distribute detail across shots by information load.

Full-reference differences from the base format:
- Main field is `detailed_description` (not `integrated_multimodal_description`).
- Establish the style in one or two English sentences **before** `[Shot 1]`.
- Insert `<Subject N>`, `<Picture N>`, `<Video N>`, `<Audio N>` at their first appearance and where their roles apply; continue using the same label later without redefining it.
- Cite `<Audio N>` in the shot or phase where its relationship is active, stating whether the signal is copied or referenced.

Natural phrasing for frame anchors: `the shot begins from <Picture 1>` / `the shot's keyframe corresponds to <Picture 2>` / `the shot ends on <Picture 3>`.

### Basic shot and dialogue rules (shared with the base guide)
- `[Shot 1]` gets no timestamp; later shots use `[Shot N] At MM:SS.mmm, the camera cuts to ...` with strictly increasing cut times. A cut must introduce new information; for distance/angle changes prefer camera motion.
- Camera motion as a natural English action: type (`Zoom In/Out`, `Push In/Pull Out`, `Pan Left/Right`, `Truck Left/Right`, `Tilt Up/Down`, `Pedestal Up/Down`, `Arc Shot`, `Tracking Shot`, `Static Shot`, `Shake Slightly/Strongly`, `POV`, `Roll Clockwise/Counterclockwise`) + amplitude (`with small/large amplitude`) + speed (`at slow/fast speed`); omit medium/normal values.
- Speakers get stable `(S1)`, `(S2)` IDs; inside `<d>` only the language tag + verbatim content. Voiceover: `says in an off-screen voiceover` + `while his lips remain completely closed`. `<scenetrans>` for dialogue across cuts; `<cutoff>` when truncated by the ending. On-screen text in English double quotes, verbatim.
- Assign `(Sx)` once by the order of actual vocal events in the target video and reuse it at every event; an `<Audio N>` bound to a speaker reuses that `(Sx)` and never assigns a new one.
- When a referenced subject speaks, keep both label and ID: `<Subject 2> (S1) turns toward the woman and says, <d>[English] ...</d>`. Off-screen: same form, marked `off-screen`. A speaker with no defined subject uses a stable voice description + `(Sx)`.
- Verbal cues that exist only inside a directly reused BGM or complete soundtrack use `<Audio N>` as the audible source — do not invent an `(Sx)`.
- When reference dialogue, narration, or lyrics are directly reused (or reperformance is requested), preserve the exact source words and original language inside `<d>`; write `[unclear]` for unintelligible spans; standardize punctuation to `, . ? !`; drop decorative repeats, emoji, and bullets. When only timbre, rhythm, emotion, or delivery is referenced, do not carry the original words over.

## `overall_soundscape` and `non_diegetic_music`

Definitions follow the base guide: `overall_soundscape` summarizes ambience and physical sounds (1–4 sentences, no dialogue); `non_diegetic_music` describes audience-only score (1–3 sentences, instrumentation, tempo, dynamics, `N/A` when absent). Never repeat dialogue or lyrics in these sections.

When reference audio is used, state its copy/reference relationship in the matching audible layer: ambience and sound effects in `overall_soundscape`, audience-only score in `non_diegetic_music`:

```text
overall_soundscape: The copied ambience layer from <Audio 1> continues throughout the target video.
non_diegetic_music: <Audio 2> is directly reused as the complete audience-only score.
```

## Judge — full-reference anti-patterns

- New reference labels invented in `summary`, `retention_analysis`, or `detailed_description`.
- An image used only to define a character/scene getting a standalone `<Picture N>` instead of living inside the subject definition.
- `(Sx)` renumbered inside audio definitions, or written in `retention_analysis`.
- `<Audio N>` created merely because a reference video contains sound.
- Directly reused dialogue paraphrased instead of verbatim; guessed words where `[unclear]` belongs.
- New target-video plot events misread as reference-fidelity losses.
- Style declared inside `[Shot 1]` instead of before it; `integrated_multimodal_description` used as the field name.
- Reference-audio relationships missing from the sound sections, or placed in the wrong layer.

## Reference files

Load with the `Read` tool only when the task needs more detail. Do not load preemptively.
- `reference/VIDEO_PROMPT_WRITING_GUIDE_ref_en.md` — the full full-reference guide: label rules, task-type decision logic, retention markers, and a complete six-section worked example.
- `../minimaxh3-t2v-prompting/reference/VIDEO_PROMPT_WRITING_GUIDE_base_en.md` — the base guide (single canonical copy shared with the t2v skill): full camera-motion table, voiceover, `<scenetrans>`/`<cutoff>`, group speech, and on-screen text rules with examples.

## Respond with

1. The final prompt in an English code block (all six sections).
2. One line confirming the label → source-asset mapping (e.g., "`<Subject 1>` = the woman in picture A, `<Video 1>` = the source clip").
3. A one-line suggested next step.
