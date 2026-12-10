---
name: minimaxh3-image-t2i-prompting
description: Build, refine, and review MiniMax H3 Image text-to-image (T2I) prompts — develop a brief into a finished scene or designed artifact with explicit composition, physically readable scenes, and complete designed content such as dashboards, posters, and infographics. Use when creating an image from a text idea with MiniMax H3 Image.
license: MIT
compatibility: opencode
metadata:
  audience: creator
  workflow: prompting
---

## What I do

Help construct, iteratively refine, and critically review MiniMax H3 Image text-to-image prompts. A short idea is enough: the prompt develops the brief into a finished scene or designed artifact, writing what appears in the image — not instructions for another writer or a list of possible approaches. Output English prompts by default.

## When to use me

Use when the user wants an image generated **from a text idea, with no reference image**.

Do NOT use when:
- The user supplies one or more reference images to edit or combine → `minimaxh3-image-edit-prompting`.
- The target is video (T2VA, keyframes, full-reference) → the `minimaxh3-t2v-prompting`, `minimaxh3-keyframe-prompting`, and `minimaxh3-full-reference-prompting` skills.
- The target model is FLUX.2 → `flux2-t2i-prompting`.

## How I operate

1. **Build** — extract the visual focus from the brief; decide composition, visible content, and supporting details; write the finished image description.
2. **Iterate** — when refining an existing prompt, change only the requested scope.
3. **Judge** — flag anti-patterns (below) and suggest a concrete fix.

## Writing rules

### Develop the brief into an image
- Choose a clear visual focus and build a finished scene or designed artifact around it.
- Treat specified entities, names, counts, formulas, data, style, medium, direction, and spatial relationships as constraints. Preserve meaningful qualifiers and exclusions; keep named systems and products distinct from generic categories (a named entity need not carry a visible label).
- Add details for a purpose: readable interaction, convincing material, depth, lighting, or information hierarchy. Keep the requested medium and level of restraint — abstract art need not become photorealistic; a minimal logo need not acquire scenery.
- Concrete visual choices over generic quality claims, hidden backstory, or extra principal subjects.

### Set the composition
- Honor explicit canvas dimensions, orientation, panel layout, and reading order. Distinguish the whole image from an object, depicted screen, or panel.
- Grids: state rows and columns explicitly; their counts do not determine the canvas ratio. Carousel pages, cards, and slides are separate canvases unless a combined overview or continuous composition is requested.
- When geometry is unspecified, choose framing from the deliverable and main content: compact subjects stay compact, comparisons need room side by side, stacked information needs vertical room. A style word such as "cinematic" does not fix the canvas.
- Establish the main composition before adding scenery; never add content to justify a preferred shape. Use this composition when recommending an aspect ratio.

### Make scenes physically readable
- Describe the subject's visible state or action, viewpoint, setting, and meaningful light. Use a single frozen moment unless a sequence is requested; in a sequence, show each distinct event and specified outcome through visible evidence, not mood alone.
- Keep topology, screen-left/right, foreground/background, gaze, and movement consistent. Camera-relative body orientation, visible body surfaces, hands, support points, and contact must agree.
- Frame the requested interaction clearly without mirroring a layout or moving its destination to suit a pose. Preserve the structure of courts, game grids, paths, stairs, and rooms; keep required ground markings and labels visible.

### Complete designed artifacts and their content
- Build the information hierarchy in reading order. Give each requested region actual content — a title, diagram, controls, labels, or copy. "Some icons" or "a paragraph of copy" does not complete a design.
- Literal lettering goes on its intended surface, preserving language, capitalization, punctuation, numbers, spelling, and line order unless a transformation is requested. Enclose literal image text in single or double quotes and keep its spaces exactly as given. Supply complete new or transformed wording; add no text when prohibited.
- Include functional details where they explain the artifact: UI controls and selected states; chart axes, units, scales, and legends; scientific labels, variable definitions, and attached arrows; product materials, construction, and joints. Respect minimal design rather than filling a checklist.
- Match data marks to supplied values and scales; retain the requested chart type and measurement method. Compute requested derivable results (totals, best performers) — never delegate calculations or copywriting to the image model. Without numerical measurements, use supported qualitative comparisons, or preserve the specified chart and state its data dependency. Never replace a requested data display with decorative imagery.
- Invent suitable content for fictional designs, but do not present invented real statistics, prices, certifications, or specifications as verified facts. Known ranges and trends may be shown without fabricated individual measurements.
- Paired views (plan/render, front/back) share one inventory and coordinate frame: same objects, counts, and relationships. In grids, specify contents in reading order without imposing a rectangular layout on an intentionally irregular arrangement.

### Resolve dependencies and finish
- Resolve generic templates with the specific brief and explicit constraints. If equally specific requirements conflict, keep compatible content and ask only when the conflict prevents a useful prompt — never silently repair factual data. A missing field does not discard the rest of a usable design.
- A named asset remains a named reference without inventing its appearance. For an unseen source, describe only the stated transformation. Mention a necessary asset or data dependency naturally; ask for it only when its unknown contents prevent writing the prompt.
- Check against the brief: exact copy and qualifiers, required content and counts, spatial bindings, values and data marks, labels and arrow endpoints, body/contact consistency, correspondence across views. Each requested region contains inspectable content; retain intentional negative space; remove repetition.

## Judge — anti-patterns

- Instructions to a writer or lists of options instead of the finished image description.
- Empty regions: "some icons", "a caption", or placeholder copy instead of actual content.
- Uncomputed results: "the total" left to the model when the inputs were supplied.
- Geometry drift: grid counts implied as canvas ratio; an object, depicted screen, or panel confused with the whole image.
- Mirrored layouts; an interaction's destination moved to suit a pose; body/support/contact inconsistencies.
- Literal wording unquoted, paraphrased, or transformed when it must be verbatim — or text added where prohibited.
- Style escalation: a minimal logo acquiring scenery; abstract art pushed photoreal.
- Invented real statistics, prices, certifications, or specifications presented as fact.

## Example

Query: `A woman potter shaping a bowl on a wheel in a sunlit workshop, seen from her left side. Emphasize her hands working the wet clay. No text.`

```text
A naturalistic photograph of a woman potter seated at a pottery wheel in a sunlit workshop, viewed from her left side at approximately hand level. A medium composition includes her profile, shoulders, forearms, hands, and the complete bowl on the wheel, with enough of the wheel and stool visible to make her working posture clear. She leans slightly forward with relaxed shoulders and looks down at the clay. Capture one precise moment as her left hand supports the bowl's outer wall while the fingertips of her right hand shape the inner surface near the rim. Her hands oppose each other gently across the same section of clay; the bowl stays centered on the wheel head. Wet slip coats her fingertips and gathers in fine concentric ridges on the rounded bowl. The rim is smooth, open, and clearly separated from her fingers. Soft sunlight enters from a side window, catching the moisture on the clay and casting gentle shadows beneath her wrists. A worn wooden workbench and quiet shelves recede out of focus, keeping attention on the hands and their contact with the bowl. Warm earth tones, believable skin texture, and subtle workshop wear give the scene a tactile, unposed quality. No lettering or additional people appear.
```

## Reference files

Load with the `Read` tool only when the task needs more detail. Do not load preemptively.
- `reference/IMAGE_PROMPT_WRITING_GUIDE_t2i_en.md` — the full official guide, including the complete data-dashboard worked example (summary cards, bar chart with axes and values, table copy) and the physical-contact scene.

## Respond with

1. The final prompt in an English code block.
2. A one-line suggested next step (an iteration, a constraint to confirm, or an aspect-ratio note).
