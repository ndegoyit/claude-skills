---
name: "awesome-design-md"
description: "Use when the user wants a page, screen or UI styled after a known site's design language (\"make it feel like Linear\", \"Stripe-style pricing page\"), or asks for a DESIGN.md: loads the matching file from VoltAgent's awesome-design-md library."
---

# Awesome DESIGN.md

A library of 84 DESIGN.md files (https://github.com/VoltAgent/awesome-design-md), each a plain-markdown analysis of a real site's design system: colour tokens, type scale, spacing, radius, components, layout rules and do/don't notes. DESIGN.md is the format introduced by Google Stitch for agents to read before generating UI.

## Available systems

1win, airbnb, airtable, aljazeera, apple, binance, bmw, bmw-m, bugatti, cal, claude, clay, clickhouse, cohere, coinbase, composio, cursor, dell-1996, dji, elevenlabs, expo, ferrari, figma, framer, hashicorp, hp, ibm, intercom, jobright, kraken, lamborghini, linear.app, lovable, mastercard, mercury, meta, minimax, mintlify, miro, mistral.ai, mongodb, mydealz, nerdwallet, nike, nintendo-2001, notion, nvidia, ollama, opencode.ai, oracle, oura, pinterest, playstation, posthog, raycast, renault, replicate, resend, revolut, runwayml, sanity, sap, sentry, shopify, slack, spacex, spotify, starbucks, stripe, supabase, superhuman, tesla, theverge, together.ai, uber, vercel, vodafone, voltagent, warp, webflow, wired, wise, x.ai, zapier

(Snapshot list; the repo may have added more. `ls design-md` in the clone is the live list.)

## How to use

1. Match the user's reference to a folder name above. If it isn't listed, say so and offer the closest one or two in feel; don't invent a system.
2. Get the file: `git clone --depth 1 https://github.com/VoltAgent/awesome-design-md` into a fresh empty directory (reuse an existing clone in this session), then read `design-md/<name>/DESIGN.md` in full. It opens with YAML front matter (colors, typography, spacing, components) followed by prose rules.
3. If the user wants the file in their project, copy it to the project root as `DESIGN.md`.
4. Build from it: map its colour, type, spacing and radius tokens to CSS variables or Tailwind theme values first, then follow its component and layout rules. Read the file's own rules before inventing anything.
5. When the user also has their own brand colours or stored colour preferences, those win for accent and brand colour; borrow the reference's structure, type rhythm, spacing and component feel.

## Boundaries

- These are style references for the user's own product. Never reproduce the reference company's logo, name, wordmark, copy, product imagery or screenshots, and never build a page that could pass as that company's real site, login or checkout.
- Proprietary fonts named in a file (e.g. Sohne) may not be licensed: use the listed system fallbacks or a close free face unless the user has the licence.
- Don't paste a whole DESIGN.md into chat; summarise the tokens you're using.