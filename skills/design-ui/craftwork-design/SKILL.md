---
name: craftwork-design
description: Design and build interfaces and pages that don't look AI-generated, using real resources from Craftwork (craftwork.design): design read, taste rules, banned AI tells, live references, brand-matched fonts, icons, templates, animated React + Tailwind components and shader backgrounds. Use when building or restyling a landing page, hero, dashboard, app screen, onboarding, pricing or marketing section, or for any craftwork.design URL.
---

# Craftwork Design (loader)

Craftwork publishes this skill at https://craftwork.design/SKILL.md with no licence for redistribution, so this folder only points to it.

1. Fetch https://craftwork.design/SKILL.md (WebFetch can summarise it, so prefer the raw text: `curl -fsSL https://craftwork.design/SKILL.md`, or open it in a browser and read the page text). Read it in full and follow it.
2. Its resource steps (find, inspect and download fonts, icons, templates, components and shaders) need Craftwork's MCP server. If it isn't connected, tell the user it's installed with `npx -y @craftwork-design/wizard@latest` and run that only after they say yes. Searching is free; downloading paid assets needs a Craftwork Pro plan.
3. Its "remember this project" step asks the user's consent first; never save project details without that yes.
4. The user's own brand colours, fonts and design system win over anything Craftwork suggests.
5. If the page can't be fetched, say so and fall back to the taste rules of the user's other design skills.
