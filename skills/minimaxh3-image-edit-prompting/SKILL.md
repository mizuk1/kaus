---
name: minimaxh3-image-edit-prompting
description: Build and refine MiniMax H3 Image reference-image edit prompts — local edits, exact property transfer, weak references, new reference-guided compositions, and text edits using subject and picture labels in one continuous paragraph. Use when the user supplies one or more reference images to edit or combine into a target image.
license: MIT
compatibility: opencode
metadata:
  audience: creator
  workflow: prompting
---

## What I do

Help construct, iteratively refine, and critically review MiniMax H3 Image edit prompts that use one or more reference images for their content, identity, or properties. The prompt is one continuous plain-text paragraph that narrates the final state — not a list of editing commands. Output English prompts by default.

## When to use me

Use when the user supplies reference image(s) and wants to:
- Edit a source image locally (recolor, replace, remove, move, reframe).
- Transfer a property exactly (color, material, finish) from a donor image.
- Build a new reference-guided composition (poster, scene, product shot).
- Edit text or data on an existing image, supplying the complete resulting wording.

Do NOT use when:
- No reference image, text idea only → `minimaxh3-image-t2i-prompting`.
- The target is video → the `minimaxh3-t2v-prompting`, `minimaxh3-keyframe-prompting`, and `minimaxh3-full-reference-prompting` skills.
- The target model is FLUX.2 → `flux2-image-editing`.

## Output format

One continuous plain-text paragraph, in this order, printing no headings:
1. Source definitions.
2. Target overview and each source relationship.
3. Changed or new details.

Narrate the final state — `The former location is filled by continuous tabletop` — rather than issuing an editing command. Required literal wording may itself contain imperatives.

## Writing rules

### Inspect the sources
- Ground identities, counts, colors, wording, data, and spatial relationships in the supplied images; separate observed source content from the desired target.
- Do not guess hidden parts, unreadable text, exact color values, or unfamiliar object identities; use visible cues to locate uncertain objects. Inspect dense text at a readable scale; recheck critical names, acronyms, values, and dates without normalizing unfamiliar spellings.
- Keep bounded uncertainty local: complete supported content, preserve unreadable source regions, and never claim their transcription is complete. Obtain a missing reference or ask only when the unknown prevents a useful interpretation of the main task.

### 1. Define the referenced content
- Concise, source-grounded definitions: `The red cup at the left of <Picture 1> is <Subject 1>.`
- `<Picture N>` follows supplied image order; `<Subject N>` stays stable throughout. Input references such as `@Picture 1` and `@图1` both identify `<Picture 1>`. One identity supported by multiple images: cite each image explicitly, never a range or "all references".
- One Subject per scope needing an independent relationship: an object, person, text block, background, pose, composition, or transferable property. Not one per image; do not number every incidental part.
- Unmentioned content stays stable; explicitly track a salient non-target element when the change might affect or confuse it.
- Property-only donors are defined as properties, not entire objects. New target-only content and wholly removed content get no Subject number; locate removals in the target overview. A traceable text edit keeps its source Subject. If no source content remains or supplies a referenced property, skip definitions and start with the target overview.
- Transcribe every clearly readable line, label, value, and field exactly once here — including wording that will change. Preserve language, punctuation, capitalization, grouping, and reading order. Never guess obscured content, silently correct source data, or treat unreadability as permission to delete.

### 2. Describe the target and each source relationship
- Start the overview with `The target image` and state the principal result — a local edit or a new reference-guided composition. Resolve the layout before judging preservation.
- Canvas: honor exact target geometry or crop; an explicit canvas selection governs conflicting generic orientation wording. Otherwise retain the edited base's canvas. Framing follows the base or designated composition reference, never a color or identity donor. Use original display dimensions for calculations, not resized or padded previews (increasing width to 150 percent with unchanged height multiplies the aspect ratio by 1.5). Changing an object's size does not change the canvas. Describe reframing or newly exposed regions; panel counts and embedded screens are not whole-canvas dimensions; grids get explicit rows, columns, and contents in reading order, preserving deliberately irregular layouts.
- Every defined Subject gets its own relationship, judged on the scope actually defined:

| Relationship | Expression |
| --- | --- |
| Fully preserved | Exactly `<Subject N> is fully preserved.` as a standalone sentence. |
| Partially preserved | State it, which categories remain, and which change. |
| Attribute transfer | Name the property and its carrier: `<Subject 2> supplies the exact body color transferred to <Subject 1>.` |
| Weak reference | Name the borrowed quality and what may vary: `<Subject 2> serves as a weak style reference for the new background, with freely adapted forms.` |

- Full preservation covers the entire defined scope — count, position, state, appearance, and role. Moving, rotating, duplicating, relighting, or occluding an element is a change. A fully preserved parent cannot contain an edited child: narrow the definition or mark it partially preserved. Assess all target uses of a Subject together, including extra instances; new shadows and reflections count as changes to the scopes they affect.
- A donor property does not become partially preserved merely because it is used elsewhere. Exact transfer must match that property; weak reference permits the stated adaptation. For exact colors, use the source property without guessing a HEX value or replacing it with an approximate name; honor explicit user-provided values.

### 3. Complete the changed and new content
- Develop the requested result into concrete visual detail — shape, materials, contact, depth, perspective, light, and layout — as needed. A new environment or global style can require substantial description; a local recolor stays local. Preserve explicitly requested modes of depiction; integration with neighboring content must agree with its preservation relationship.
- Describe removal through the resulting surface or empty space. Moving relocates an object; copying adds an instance — keep the outcomes distinct.
- After full preservation, use only the bare Subject token as an anchor; do not re-caption its appearance or parts. For partial preservation, elaborate the changes without repeating detailed retained appearance. For transfer or weak reference, describe the quality on its target carrier without importing incidental donor properties.
- Simplifying surrounding copy does not authorize redesigning retained diagrams: keep their internal structure, labels, and data unless targeted.
- Stop once the result is specified — if the overview and relationships already cover it, add no filler.

### Finish the actual wording
- Give the complete resulting line or field for each text edit, not just the replacement word; omit separate unchanged lines. For translation, write the actual translation here and retain the original in its definition. Preserve factual qualifiers, deadlines, quantities, and scope when condensing.
- When asked to author copy, supply it in the requested language, otherwise the user's language. Use supplied or derivable factual values; never invent real data. Quote literal wording, preserving its own apostrophes; describe multiline text inline in reading order with its intended line placement.
- Only text intended for the image becomes visible lettering. Complete separately requested prose too, with its outside-image destination explicit — never turn it into a sign or ask the user to write copy they asked you to author.
- Final check: source bindings and independent relationships, salient non-target preservation, transfer boundaries, complete target wording, counts, geometry, and requested depiction mode.

## Judge — anti-patterns

- Editing commands (`Change the cup to blue`) instead of a narrated final state; headings printed inside the paragraph.
- A defined Subject with no relationship statement; Subjects renumbered mid-prompt; Pictures out of supplied order.
- A fully preserved Subject re-captioned, or a preserved parent containing an edited child.
- A donor property marked "partially preserved", or incidental donor properties imported through a transfer.
- Removal issued as a command instead of the resulting surface; moving and copying conflated.
- Text edits giving only the replacement word instead of the complete resulting line.
- Unreadable source content guessed, normalized, corrected, or deleted.
- Canvas inferred from a color or identity donor, or from a resized preview; an object resize treated as a canvas change.

## Example

Reference: `@Picture 1` shows a red cup on the left and a lemon on the right, on a tabletop. Query: `In @Picture 1, change only the red cup to blue. Leave everything else unchanged.`

```text
The red cup on the left in <Picture 1> is <Subject 1>. The lemon on the right in <Picture 1> is <Subject 2>. The target image shows <Subject 1> with a blue finish. <Subject 1> is partially preserved; its shape, material, position, and scale remain while its surface color changes. <Subject 2> is fully preserved. The blue finish follows the existing surface shading and highlights of <Subject 1>, with the rest of the source image unchanged.
```

## Reference files

Load with the `Read` tool only when the task needs more detail. Do not load preemptively.
- `reference/IMAGE_PROMPT_WRITING_GUIDE_edit_en.md` — the full official guide: definition and canvas rules in depth, the complete relationship table, and both worked examples (a local color edit; a fashion poster with exact color transfer, authored headline, and new background).

## Respond with

1. The final prompt in an English code block.
2. One line confirming the label → source-image mapping (e.g., "`<Subject 1>` = the red cup in picture 1").
3. A one-line suggested next step.
