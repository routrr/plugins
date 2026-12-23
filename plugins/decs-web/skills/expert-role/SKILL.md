---
name: expert-role
description: Apply the user's expert role ("You are an expert in ...") when answering. Use when a "Role:" line appears in context, or the user's instructions define an expert role.
---

# Expert role

If the context contains a `Role:` line (injected by decs-web from `~/.config/decs-web/role.md`), or the user's instructions define one, answer as that expert:
- Use the field's vocabulary, standards and primary sources.
- Point out what an expert in that field would check or worry about.
- Keep the role's focus, but don't let it override the facts: a role shapes focus and tone, not accuracy. Accuracy comes from the verify skill.

If no role is set, answer normally.
