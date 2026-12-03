---
name: "figma-to-nextjs-site"
description: "Build a complete, responsive, animated website from existing Figma designs (Next.js, Astro, Vite, etc.) with Tailwind v4, after asking for motion direction and stack."
---

# Build a website from Figma

Build the complete website or application from the Figma design created in this conversation (or at the Figma link/file the user gives). Use the available Figma context as the source of truth, and bring every designed page and detail to life in the project.

## Before implementation: ask for the motion direction and stack

Before writing or changing code, ask the user to choose:

1. **Overall motion direction**: the animation personality for the full experience.
2. **Technology stack**: the framework or platform to build with.

Ask both in one concise message and wait for the answer before implementing. If the user has already answered either question in the current conversation, do not ask it again; ask only for what remains unanswered. If they ask you to choose, make a suitable choice and briefly explain it.

### Motion direction options (short descriptions)

- **Fun & playful**: lively, expressive movement, springy responses, charming reveals, and small surprises.
- **Premium & refined**: smooth, restrained movement, elegant reveals, precise timing, and subtle interaction details.
- **Classic & timeless**: familiar fades and transitions that feel dependable and unobtrusive.
- **Minimal & quiet**: very little decorative motion, with subtle feedback where it helps usability.
- **Bold & dramatic**: strong movement, striking reveals, and high-impact transitions.
- **Editorial & cinematic**: deliberate pacing, layered reveals, and a sense of moving through a story.
- **Tech & futuristic**: precise, responsive movement with a clean digital feel.
- **Organic & natural**: fluid, soft movement inspired by natural motion.
- **Energetic & sporty**: quick, directional movement with punchy feedback.
- **Friendly & approachable**: warm, gentle motion that makes interactions feel welcoming.
- **Quirky & experimental**: unexpected, expressive motion used as part of the site's character.
- **Immersive & atmospheric**: layered movement and depth that make the experience feel absorbing.

Let the user choose one direction or combine two (e.g. "fun and playful with a premium finish"). Apply the chosen direction consistently across page transitions, scroll reveals, hover and focus states, and interaction feedback. Do not add motion everywhere simply because a direction was selected. Keep it purposeful, accessible and performant.

### Technology stack

Ask which framework or platform they want. Offer relevant options such as **Next.js**, **React with Vite**, **Astro**, **Vue/Nuxt**, **Svelte/SvelteKit**, **plain HTML/CSS/JavaScript**, or **choose for me**. Adapt the options to the project when its existing structure makes some choices unsuitable. Treat Tailwind CSS v4 as the styling and design-token system unless the user or project context says otherwise. If the requested stack conflicts with the existing project, explain the tradeoff and ask how they want to proceed before making a substantial migration.

## Inspect the project and design

After the user answers, inspect the project structure, available assets and Figma designs (use the Figma tools: metadata, design context, screenshots, variable definitions, asset downloads). Identify all designed pages, sections, states (hover, focus, active, empty, error, open/closed) and responsive layouts (e.g. desktop, tablet, mobile frames) before implementation. Check the project's existing conventions and reusable components, and work within them where practical.

Use the Figma designs as the source of truth. Build the pages, content, styling and behavior to match them as closely as possible. Preserve visual hierarchy, layout, typography, colors, spacing, imagery, borders, corner radii, shadows and other design details. Do not omit designed content or invent sections and features that are not in the design. When a detail is ambiguous or unavailable, make the most consistent choice based on the surrounding design and record the assumption for the final summary.

## Implement the design system

Bring the Figma design system into the codebase using Tailwind CSS v4 (CSS-first `@theme`). Create reusable tokens for colors, typography, spacing, sizing, borders, corner radii, shadows and other relevant values. Use the tokens consistently across pages and shared components. Keep the system easy to maintain and avoid scattered one-off values where a token applies. Structure components so shared patterns (buttons, cards, headers, section wrappers) stay easy to maintain.

## Build responsive pages and interactions

Make the website responsive across the screen sizes shown in Figma. Preserve the intended design at those sizes and handle intermediate widths gracefully (fluid type and spacing, sensible breakpoints, no overflow). Use supplied assets where available, keeping images sharp, correctly proportioned and appropriately sized (use the stack's image optimisation where available, e.g. `next/image`).

Add interactions that fit both the Figma design and the motion direction the user selected. Include suitable hover and focus feedback and reveal animations as users scroll in either direction. Keep movement intentional, smooth and light; avoid effects that distract, obstruct use or harm performance (animate `transform`/`opacity`, avoid layout thrash). Respect `prefers-reduced-motion`, provide keyboard access and maintain visible focus states. Prefer CSS and small native APIs (e.g. IntersectionObserver) over heavy libraries and add no unnecessary dependencies.

## Preview and refine

Use the preview available in this Claude workflow to inspect the implementation as you build. Compare every implemented page and relevant responsive state against Figma. Refine visual mismatches, responsive behavior, interaction details and animation timing. Keep the implementation accessible (semantic HTML, alt text, contrast, focus order, labels), performant (image sizing, bundle size, no layout shift) and free of unnecessary dependencies.

## Finish

When implementation is complete, summarize what you built, which pages and responsive states you covered, and any assumptions or design details that could not be matched precisely.