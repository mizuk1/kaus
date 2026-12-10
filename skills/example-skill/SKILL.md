---
name: example-skill
description: Use ONLY when the user asks for a demonstration of opencode's skill file format. Shows the canonical frontmatter and body layout for a SKILL.md file.
license: MIT
compatibility: ">=1.0.0"
metadata:
  author: example
---

# Example Skill

This is a template skill showing the canonical structure of a `SKILL.md` file.
It does not perform any real work; it exists purely to illustrate the schema.

## When to use this skill

Trigger when the user asks to see what a skill file looks like, or wants a
reference for creating their own skill.

## When NOT to use this skill

- Writing actual application code.
- General questions about opencode that aren't about skill authoring.

## Body

The body is plain markdown. Use headings, lists, and code blocks freely.

```bash
echo "Skills are markdown files with YAML frontmatter."
```

## References

- Skill directory format: `<name>/SKILL.md`
- `name` must be lowercase hyphen-separated, up to 64 chars, and match the folder name.
- Front-load concrete trigger keywords in `description`; gate with "Use ONLY when..." if the skill should stay quiet on adjacent topics.
- Optional frontmatter fields: `license`, `compatibility`, `metadata` (string-string map).