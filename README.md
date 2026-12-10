# claude-skills

My Claude Code skills (225), grouped by what they do.

Real folders live in `skills/<category>/<name>/`. `.claude/skills/<name>` holds a symlink to each one, so sessions with this repo attached load them all. See CLAUDE.md for how new skills get added.

## How to use these skills

Start a session with your project repo **and** `claude-skills` selected, then use one of the prompts below.

When `claude-skills` sits next to another repo, its skills only load for files inside `claude-skills`. That's why the prompts run `./install.sh` first: it copies every skill into `~/.claude/skills/` so the skills also work on your project. If `claude-skills` is the only repo in the session, skip the install step and just say "use my skills from the repo".

**General prompt** (Claude picks the skills itself):

```
Before starting, run ./install.sh in the claude-skills repo so all my skills are available.
Then read claude-skills/README.md, pick the skills that fit this task, tell me which ones
you chose and why in one line each, and use them.

Task: <describe what you want>
```

**When you know the category:**

```
Install my skills from the claude-skills repo (./install.sh). For this task, use the skills
in skills/design-ui/ and skills/animation-video/ — pick the 2–3 that fit best.

Task: redesign the landing page in this repo with a scroll-driven hero animation.
```

**When you know the exact skills:**

```
Run ./install.sh from claude-skills, then use the impeccable, gsap and web-seo skills to
build a landing page for my bakery in this repo.
```

**For new skills:**

```
Here's a new skill (attached zip / link). Install it, file it in the right category in the
claude-skills repo following its CLAUDE.md, and push.
```

## Categories

- [Design & UI](#design--ui) (21)
- [Figma](#figma) (24)
- [3D (Three.js)](#3d-threejs) (16)
- [Animation, Video & Media Editors](#animation-video--media-editors) (23)
- [Vercel Platform](#vercel-platform) (41)
- [Vercel Plugin Maintenance](#vercel-plugin-maintenance) (6)
- [Development Workflow & Planning](#development-workflow--planning) (23)
- [Code Quality, Testing & Engineering](#code-quality-testing--engineering) (19)
- [Browser & Computer Automation](#browser--computer-automation) (7)
- [Research & Data](#research--data) (9)
- [Writing, Copy & Marketing](#writing-copy--marketing) (12)
- [Thinking, Ideation & Handoffs](#thinking-ideation--handoffs) (11)
- [Documents & Office Files](#documents--office-files) (8)
- [Personal & Skill Authoring](#personal--skill-authoring) (5)

## Design & UI

`skills/design-ui/`

| Skill | What it does |
|---|---|
| `accessibility-review` | Run a WCAG 2.1 AA accessibility audit on a design or page. Trigger with "audit accessibility", "check a11y", "is this accessible?", or when reviewing a design for color… |
| `app-store-screenshots` | Use when building App Store or Google Play screenshot pages, generating exportable marketing screenshots for iOS, macOS or Android apps, or scaffolding a screenshot editor with… |
| `awesome-design-md` | Use when the user wants a page, screen or UI styled after a known site's design language (\"make it feel like Linear\", \"Stripe-style pricing page\"), or asks for a DESIGN.md:… |
| `better-interface` | Reviews a screen, flow or whole interface across accessibility, layout, writing, typography, colour, UI polish and motion and returns one ranked report; also routes to focused… |
| `brand-landingpage` | Brand-first landing page designer: runs a brand-identity interview (colours, type, shape language), then generates and iterates a landing page via Google Stitch with deployable… |
| `checklist-design` | Design review grounded in Checklist Design's 100+ checklists: audit (item by item: present, partial, missing) or critique (quick peer feedback). Use when someone shares a… |
| `craftwork-design` | Design and build interfaces and pages that don't look AI-generated, using real resources from Craftwork (craftwork.design): design read, taste rules, banned AI tells… |
| `design-critique` | Get structured design feedback on usability, hierarchy, and consistency. Trigger with "review this design", "critique this mockup", "what do you think of this screen?", or when… |
| `design-from-reference-image` | Use when the user gives a reference picture or screenshot to design from. Recreate it exactly, nothing added or removed; only the text content and brand tokens change. |
| `design-handoff` | Generate developer handoff specs from a design. Use when a design is ready for engineering and needs a spec sheet covering layout, design tokens, component props, interaction… |
| `design-system` | Audit, document, or extend your design system. Use when checking for naming inconsistencies or hardcoded values across components, writing documentation for a component's… |
| `design-taste-frontend` | tasteskill 2.5.1, the anti-slop frontend skill. Builds professional company websites at the level of figma.com and x.ai: plain copy in a voice of its own, one system, one… |
| `emil-design-eng` | Emil Kowalski's design-engineering philosophy for UI polish, component design, animation decisions and invisible details: use when building or reviewing a component's… |
| `frontend-ui-engineering` | Builds production-quality, accessible, responsive user-facing UIs: interfaces, pages, components, layouts, WCAG accessibility and state, so the output looks production-grade… |
| `hallmark` | Design skill for websites and new pages that look designed, not generated. Use when the user asks to build or design something new, or names Hallmark. Never use it on an… |
| `impeccable` | Use to design, redesign, critique, audit, polish or animate a frontend: websites, landing pages, dashboards, app UI, components, native iOS/Android screens, or a design system… |
| `refactoring-ui` | Audit and fix visual hierarchy, spacing, color, and depth in web UIs. Use when the user mentions "my UI looks off" (or amateur/unprofessional), "fix the design"… |
| `shadcn` | Official shadcn skill: add, search, fix, debug, style and compose shadcn/ui components and projects, including chat interfaces, registries, presets and any project with a… |
| `tailwind-design-system` | Build scalable design systems with Tailwind CSS v4, design tokens, component libraries and responsive patterns. Use when creating component libraries, implementing design… |
| `ui-ux-pro-max` | UI/UX design intelligence for web, mobile and desktop: use when designing, building, reviewing or fixing pages, components, design systems, accessibility, interaction, layout,… |
| `web-design-guidelines` | Review UI code for Web Interface Guidelines compliance. Use when asked to \"review my UI\", \"check accessibility\", \"audit design\", \"review UX\", or \"check my site against… |

## Figma

`skills/figma/`

| Skill | What it does |
|---|---|
| `brand-identity-kit` | Build a complete, client-ready brand identity system in Figma from an approved logo, then export every deliverable into numbered Google Drive folders. Covers the logo kit… |
| `figma-3d-transforms` | Add or edit 3D transforms — depth, perspective, z-axis rotation, tilt, isometric, and parallax looks that flat 2D rotation cannot express. Use whenever a request reaches into… |
| `figma-code-connect` | Creates and maintains Figma Code Connect template files that map Figma components to code snippets. Use when the user mentions Code Connect, Figma component mapping,… |
| `figma-code-workflows` | Import or upload local HTML or project files into Figma, choose editable Design frames, runnable Code Layers or standalone Code (also known as Make), and repair imported… |
| `figma-create-new-file` | Always use this skill when the user wants to create a new Figma Design, FigJam, or Slides file. You MUST invoke this skill BEFORE every `create_new_file` tool call. |
| `figma-design-to-code` | **MANDATORY prerequisite** — you MUST invoke this skill BEFORE calling the `get_design_context` Figma MCP tool. You MUST trigger this skill whenever the user wants to… |
| `figma-device-chrome` | Add the fixed device/browser chrome UI-kit header (status bar + URL bar) from the Components page above each page's main site header on desktop, tablet and mobile screens. |
| `figma-flow-sections` | Use when the user asks to tidy, organise or section a Figma page whose screens belong to one or more flows, when new screens must be added to an existing flow section, or when… |
| `figma-generate-design` | Use this skill alongside figma-use when the task involves translating an application page, view, or multi-section layout into Figma. Triggers: 'write to Figma', 'create in… |
| `figma-generate-diagram` | MANDATORY prerequisite — load this skill BEFORE every `generate_diagram` tool call. NEVER call `generate_diagram` directly without loading this skill first. Trigger whenever… |
| `figma-generate-library` | Build or update a professional-grade design system in Figma from a codebase. Use when the user wants to create variables/tokens, build component libraries, create individual… |
| `figma-generative-plugins` | **MANDATORY prerequisite** — load this skill before calling `create_generative_plugin` or `update_generative_plugin`. Use when the user asks to create, author, change, fix, or… |
| `figma-implement-motion` | Translates Figma motion and animations into production-ready application code. Use when implementing animation/motion from a Figma design — user mentions "implement this… |
| `figma-prototype` | Build and wire Figma prototypes via the Plugin API: page links, component variants, overlays, animations, video, scroll, flow starting points, and verification. |
| `figma-shaders` | **MANDATORY prerequisite** — load this skill before calling `create_shader` or `update_shader`. Use when the user asks to create, author, change, fix, or iterate on a shader… |
| `figma-spec` | This skill is required to create, read, edit, review, or comment on Figma specs. You must read it when working on a PRD, brief, RFC or any kind of document in either a… |
| `figma-swiftui` | SwiftUI ↔ Figma translation. Use whenever the user mentions Swift, SwiftUI, iOS, iPhone, or iPad — in EITHER direction — translating a Figma design into SwiftUI (design →… |
| `figma-to-nextjs-site` | Build a complete, responsive, animated website from existing Figma designs (Next.js, Astro, Vite, etc.) with Tailwind v4, after asking for motion direction and stack. |
| `figma-use` | **MANDATORY prerequisite** — you MUST invoke this skill BEFORE every `use_figma` tool call. NEVER call `use_figma` directly without loading this skill first. Skipping it causes… |
| `figma-use-figjam` | This skill helps agents use Figma's use_figma MCP tool in the FigJam context. Can be used alongside figma-use which has foundational context for using the use_figma tool. |
| `figma-use-motion` | Motion / animation context for the `use_figma` MCP tool — animating Figma nodes via manual keyframes, animation styles, easing, and timeline duration. Load alongside figma-use… |
| `figma-use-slides` | This skill helps agents use Figma's use_figma MCP tool in the Slides context. Can be used alongside figma-use which has foundational context for using the use_figma tool. |
| `generate-project-plan` | Generate a FigJam project plan board from a PRD plus codebase context. Interactive flow: research → propose sections → per-section deep research → per-section content +… |
| `video-interaction-mapper` | This skill should be used when the user asks to analyze a UI screen recording and map interaction states into Figma. Trigger for requests such as \"put video frames in Figma\",… |

## 3D (Three.js)

`skills/3d-threejs/`

| Skill | What it does |
|---|---|
| `build-threejs-scroll-worlds` | Build rich, scroll-controlled real-time Three.js experiences as one persistent 3D world whose camera, lighting, atmosphere, materials, objects, DOM story, and… |
| `shader-dev` | Comprehensive GLSL shader techniques for creating stunning visual effects — ray marching, SDF modeling, fluid simulation, particle systems, procedural generation… |
| `threejs` | Three.js for 3D on the web: scenes, cameras, geometry, materials, lighting, textures, glTF loading, animation, interaction and raycasting, shaders, post-processing, React Three… |
| `threejs-animation` | Three.js keyframe, skeletal and morph-target animation, procedural motion and clip blending, on WebGL or WebGPU and TSL. Use when animating objects, playing glTF animations,… |
| `threejs-asset-pipeline` | Shrink glTF assets for Three.js with gltf-transform: inspect, validate and optimise, Draco, meshopt and quantisation, KTX2, WebP and AVIF textures, matching loader setup, and… |
| `threejs-fundamentals` | Three.js scene setup: scenes and fog, cameras, renderer and tone mapping, the animation loop, object hierarchies, transforms, core maths and cleanup, on WebGL or WebGPU and… |
| `threejs-geometry` | Create and shape Three.js geometry: built-in shapes, 3D text, vertex buffers and attributes, merging, instancing, batching, point clouds and lines, on WebGL or WebGPU and TSL.… |
| `threejs-interaction` | Three.js picking with raycasting, camera controls, transform gizmos, drag, hover and box selection, same under WebGL and WebGPU. Use when handling mouse, touch or keyboard… |
| `threejs-lighting` | Three.js light types and physical units, shadow maps, HDR environment lighting, light probes and lighting performance, on WebGL or WebGPU and TSL. Use when adding or tuning… |
| `threejs-loaders` | Load Three.js assets: glTF with Draco, meshopt and KTX2 compression, other model formats, textures, HDR and EXR environments, progress, caching, cloning and disposal. Use when… |
| `threejs-materials` | Choose and configure Three.js materials: unlit, diffuse, specular, PBR, toon, point and line materials, blending and stencil, environment response, and WebGPU node-material and… |
| `threejs-performance` | Measure and optimise Three.js speed: render stats, memory, fewer draw calls via merging, instancing, batching and LOD, fill rate, shadows, CPU work per frame, shader stalls and… |
| `threejs-postprocessing` | Three.js post-processing: composer pass chains, built-in renderer effects and the WebGPU/TSL node pipeline for bloom, depth of field, ambient occlusion and custom screen… |
| `threejs-react-three-fiber` | Build Three.js scenes from React with React Three Fiber and drei: renderer setup, the scene graph as JSX, frame loop, state and loading hooks, pointer events and adaptive… |
| `threejs-shaders` | Custom GLSL vertex and fragment shaders for Three.js: uniforms, varyings, shader chunks, extending built-in materials, instanced attributes, and the same effects as TSL node… |
| `threejs-textures` | Three.js textures: image loading, colour spaces, UV channels and transforms, canvas to HDR and KTX2 textures, render targets and texture memory. Use when working with images on… |

## Animation, Video & Media Editors

`skills/animation-video/`

| Skill | What it does |
|---|---|
| `gsap` | Official GSAP skills: tweens, easing, stagger, timelines, ScrollTrigger scroll animation, plugins, utils, React (useGSAP) and other frameworks, performance and reduced motion.… |
| `imgly-build` | Build a custom editor with the IMG.LY CE.SDK (embeddable, white-label): photo, video or Canva-like design editor, templates, print and merch customiser, social posts, collage,… |
| `imgly-cesdk` | Build a custom photo, video or design editor with the IMG.LY CreativeEditor SDK (CE.SDK): Canva-like editors, templates, print and merch customisers, social posts, crop,… |
| `imgly-docs` | Look up IMG.LY SDK (CE.SDK) docs: guides, API signatures, config options, setup and licensing for Web, Swift, Android, Flutter and React Native. Use for how-do-I or exact-API… |
| `imgly-explain` | Explain how the IMG.LY SDK (CE.SDK) works: scenes, blocks, pages, fills, effects, timeline, rendering, export, asset sources and plugins. Use for how-does-X-work or why… |
| `motion-design` | Applies motion design principles to create emotionally-driven, technically sound animations and transitions. Provides timing, easing, choreography, and Disney animation… |
| `remotion` | Make videos with code using Remotion (React): create a new video or project, animate content and effects, captions, map animations, reusable Elements, media handling, preview… |
| `remotion-best-practices` | Router for all Remotion skills: start here for any Remotion (React video) task to load the right reference for creating, markup, captions, maps, Elements, media, Studio,… |
| `remotion-captions` | Remotion: transcribe audio and display or animate captions and subtitles in a Remotion video. |
| `remotion-create` | Remotion: create a new video or composition, and set up a new Remotion project when none exists. |
| `remotion-docs` | Remotion: search the official Remotion documentation for APIs, components and how-tos. |
| `remotion-elements` | Remotion: install Elements (reusable video components such as titles, backgrounds, charts and caption styles) into a Remotion project with npx remotion elements use, or… |
| `remotion-interactivity` | Remotion: structure markup so layers, timing and styles are editable in Remotion Studio. Use when writing a new composition or restructuring existing markup. |
| `remotion-license` | Remotion: find licence information, FAQs, terms and where to buy a Remotion company licence. |
| `remotion-maps` | Remotion: map animations in video, such as route lines, flying between places and animated map scenes, with free map data and no API key. |
| `remotion-markup` | Remotion: best practices for content, animation and effects when writing Remotion React markup (timing, sequences, transitions, text, images, audio). |
| `remotion-multimedia` | Remotion: work with media files through Mediabunny (reading metadata, duration, frames, converting and decoding audio or video) in a Remotion project. |
| `remotion-render` | Remotion: export a video as MP4, a still image, or an editable OpenTimelineIO timeline. Never ask for or print a licence key; the user passes it. |
| `remotion-saas` | Remotion: build an app or SaaS product around Remotion, such as user-generated or templated videos rendered on demand. |
| `remotion-studio` | Remotion: preview a video in Remotion Studio. |
| `remotion-upgrade` | Remotion: upgrade Remotion and its related packages to a newer version. |
| `stageshow` | Build faux product UI that looks real, as a still or an animated cursor demo: browser and app windows, dashboards, phones, notifications, terminals and bento grids for… |
| `text-to-lottie` | Create, edit or fix Lottie/Bodymovin JSON animations: text-to-Lottie, SVG/logo/type animation, loaders, icons, UI microinteractions, lower thirds, data and chart animations,… |

## Vercel Platform

`skills/vercel/`

| Skill | What it does |
|---|---|
| `access-protected-vercel-deployment` | Access and test Vercel deployments protected by Vercel Authentication, SSO, or Deployment Protection. Use when curl, agent-browser, Playwright, or another automated request… |
| `ai-gateway` | Vercel AI Gateway guidance for setup, model discovery, authentication, routing, fallbacks, virtual models, evaluation models, BYOK, budgets, spend reporting, observability,… |
| `ai-sdk` | Vercel AI SDK expert guidance. Use when building AI-powered features — chat interfaces, text generation, structured output, tool calling, agents, MCP integration, streaming,… |
| `auth` | Authentication integration guidance — Clerk (native Vercel Marketplace), Better Auth, Descope, and Auth0 setup for Next.js applications, plus Sign in with Vercel, Vercel… |
| `bootstrap` | Project bootstrapping orchestrator for repos that depend on Vercel-linked resources (databases, auth, and managed integrations). Use when setting up or repairing a repository… |
| `botid` | Protect specific routes and server actions from bots in code with Vercel BotID (`botid` npm package). Use when installing BotID, calling `initBotId()` or `checkBotId()`,… |
| `build-agents` | Default guidance for building AI agents. Use for generic requests to build, create, scaffold, design, architect, or implement an AI agent, agent app, tool-calling agent,… |
| `cdn-caching` | Debug Vercel CDN caching — cache hit rate, stale content, revalidation behavior, ISR + PPR, per-request cache reasons (cacheReason) and PPR state (ppr_state), and costs. |
| `chat-sdk` | Vercel Chat SDK expert guidance. Use when building multi-platform chat bots — Slack, Telegram, Microsoft Teams, Discord, Google Chat, GitHub, Linear — with a single codebase.… |
| `client-side-security` | Protect what runs in your users' browsers on Vercel with a Content-Security-Policy header and Page Integrity script monitoring. Use when adding or debugging a CSP, choosing… |
| `create-a-backend` | Backend architecture guidance. Use when planning, building, or migrating an API or backend; choosing between Functions, Services, containers, Daemons, Workflow, Queues, and… |
| `custom-metrics` | Emit and query Vercel Custom Metrics. Use proactively whenever you write or change server code that runs as a Vercel Function (route handlers, API routes, server actions,… |
| `daemons` | Vercel Daemons guidance — long-running background workers built from a Dockerfile and declared under the `daemons` key in vercel.json. Use when running queue consumers,… |
| `deploy-to-vercel` | Deploy applications and websites to Vercel: \"deploy my app\", \"deploy and give me the link\", \"push this live\" or \"create a preview deployment\". |
| `deployments-cicd` | Vercel deployment and CI/CD expert guidance. Use when deploying, promoting, rolling back, inspecting deployments, building with --prebuilt, or configuring CI workflow files for… |
| `domains` | Search, register, connect, transfer, and renew domain names on Vercel using the CLI or Domains Registrar API. Use for domain availability and pricing, custom domains, DNS… |
| `env-vars` | Vercel environment variable expert guidance. Use when working with .env files, vercel env commands, Secret or Config variable types, OIDC tokens, or managing… |
| `eve` | eve framework guidance for durable AI agents and agent-powered applications. Use when creating, editing, or debugging an eve project, when the user explicitly asks for eve, or… |
| `flags-sdk` | Implement feature flags in Next.js or SvelteKit code with the Flags SDK (`flags` npm package). Use when installing or configuring the SDK, declaring flags with `flag()`,… |
| `is-agentic` | Score how ready a website, domain, or public MCP endpoint is for AI agents using Is Agentic, and read or act on the resulting report. Use when asked to check a site's agent… |
| `knowledge-update` | Corrects outdated LLM knowledge about the Vercel platform and introduces new products. Injected at session start. |
| `marketplace` | Vercel Marketplace expert guidance — discovering, installing, and managing third-party integrations via the `vercel integration` CLI. Use when building any app that needs an… |
| `microfrontends` | Guide for building, configuring, and deploying microfrontends on Vercel. Use this skill when the user mentions microfrontends, multi-zones, splitting an app across teams,… |
| `offload-to-sandbox` | Offload heavy builds, full test suites and parallel experiments from the local machine to Vercel Sandboxes with the `vercel sandbox` CLI. Use when a local machine is overloaded… |
| `queues` | Vercel Queues guidance — durable topics with at-least-once delivery, independent consumer groups, retries, delays, and idempotency keys via @vercel/queue (JS) or vercel-queue… |
| `react-best-practices` | Vercel's React and Next.js performance rules (70 rules in 8 categories ordered by impact - eliminating waterfalls, bundle size, server-side performance, client-side data… |
| `routing-middleware` | Vercel Routing Middleware guidance — request interception before cache, rewrites, redirects, personalization. Works with any framework. Supports Edge, Node.js, Bun, and Python… |
| `runtime-cache` | Vercel Runtime Cache API guidance — ephemeral per-region key-value cache with tag-based invalidation. Shared across Functions, Routing Middleware, and Builds. Use when… |
| `vercel-agent` | Vercel Agent guidance — dashboard and Slack chat, code review, Security Review, production investigation, approved actions, and product installation. Use when configuring or… |
| `vercel-cli` | Vercel CLI expert guidance. Use when deploying, managing environment variables, linking projects, viewing logs, querying metrics, debugging a deployed app on Vercel (errors,… |
| `vercel-connect` | Vercel Connect expert guidance for securely obtaining scoped credentials for third-party services on behalf of apps or users. Use when wiring up provider API access, OAuth,… |
| `vercel-firewall` | Vercel Firewall expert guidance — automatic DDoS mitigation, the Vercel WAF (custom rules, IP blocking, managed rulesets, rate limiting), Attack Mode, system bypass, bot… |
| `vercel-flags` | Feature flags, A/B tests, and gradual rollouts with Vercel Flags, in any app or framework. Use whenever the user is planning, adding, changing, or cleaning up a feature flag,… |
| `vercel-functions` | Vercel Functions expert guidance — Node.js/Bun/Python runtimes, Fluid Compute, long-duration (30 min) functions, large functions (5 GB bundles), Docker/OCI container images,… |
| `vercel-sandbox` | Vercel Sandbox guidance — ephemeral Firecracker microVMs for running untrusted code safely. Supports AI agents, code generation, and experimentation. Use when executing… |
| `vercel-schedules` | Vercel Schedules guidance — run a private function, route, or Vercel Queues topic on a cron cadence or once at a set time. Covers static schedules in vercel.json, dynamic… |
| `vercel-services` | Configure and troubleshoot Vercel Services for multiple frontends and backends in one project. Use when composing a polyglot or multi-service application on one Vercel… |
| `vercel-storage` | Vercel storage expert guidance — Blob, Global Config (formerly Edge Config), and Marketplace storage (Neon Postgres, Upstash Redis). Use when choosing, configuring, or using… |
| `vercel-tracing` | Set up OpenTelemetry instrumentation for Vercel Tracing and query the resulting spans. Use when adding or fixing `@vercel/otel`, wiring a framework's server startup hook… |
| `verification` | Full-story verification — infers what the user is building, then verifies the complete flow end-to-end: browser → API → data → response. Triggers on dev server start and 'why… |
| `workflow` | Vercel Workflow SDK expert guidance. Use when building durable workflows, long-running tasks, API routes or agents that need pause/resume, retries, step-based execution, or… |

## Vercel Plugin Maintenance

`skills/vercel-plugin-dev/`

| Skill | What it does |
|---|---|
| `benchmark-agents` | Advanced AI agent benchmark scenarios that push Vercel's cutting-edge platform features — Workflow SDK, AI Gateway, MCP, Chat SDK, Queues, Flags, Sandbox, and multi-agent… |
| `benchmark-e2e` | End-to-end benchmark suite for vercel-plugin. Runs realistic projects through skill injection, launches dev servers, verifies everything works, analyzes conversation logs, and… |
| `benchmark-testing` | Create and launch benchmark test projects to exercise vercel-plugin skill injection across realistic scenarios. Sets up isolated directories, installs the plugin, and spawns… |
| `plugin-audit` | Audit vercel-plugin performance on real-world projects. Extracts tool calls from Claude Code conversation logs, tests hook matching against actual inputs, identifies pattern… |
| `release` | Release vercel-plugin — run gates, bump version, generate artifacts, commit, and push. Use when asked to "release", "ship", "bump and push", or "cut a release". |
| `vercel-plugin-eval` | Run live eval sessions against the vercel-plugin to verify hook behavior, skill injection, dedup correctness, and coverage. Launches real Claude Code sessions via WezTerm,… |

## Development Workflow & Planning

`skills/dev-workflow/`

| Skill | What it does |
|---|---|
| `brainstorming` | You MUST use this before any creative work - creating features, building components, adding functionality, modifying behavior, or planning anything new, in software or out of… |
| `diagnosing-superpowers` | Use when a superpowers session went wrong and your human partner wants to know why — repeated work, ignored plans, stumbles, poor results, a skill that didn't fire, "it took… |
| `dispatching-parallel-agents` | Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies |
| `executing-plans` | Use when executing an implementation plan in the current session as the implementer yourself — your human partner chose inline execution, or no subagent tool is available |
| `finishing-a-development-branch` | Use when implementation is complete, all tests pass, and you need to decide how to integrate the work |
| `implement` | Implement a piece of work based on a spec or set of tickets. |
| `implement-spec` | Implement a specification in code. |
| `loop-me` | Grill me about specs for the workflows I want to build, within this workspace. |
| `pr` | Use when writing a PR body. |
| `prototype` | Build a throwaway prototype to answer a design question. Use when the user wants to sanity-check whether a state model or logic feels right, or explore what a UI should look like. |
| `retro` | Conduct a retrospective on a coding session. |
| `setup-matt-pocock-skills` | Configure this repo for the engineering skills: set up its issue tracker, triage label vocabulary, and domain doc layout. Run once before first use of the other engineering skills. |
| `spec-driven-development` | Creates specs before building: use when starting a new project, feature or significant change with no spec yet, when drafting a PRD or requirements with objectives and scope,… |
| `subagent-driven-development` | Use when executing implementation plans with independent tasks in the current session |
| `to-spec` | Turn the current conversation into a spec or PRD and publish it to the project's issue tracker or docs: no interview, just a synthesis of what has already been discussed. |
| `to-tickets` | Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in… |
| `triage` | Move issues and external PRs through a state machine of triage roles, categorise, verify, grill if needed, and write agent-ready briefs. |
| `using-git-worktrees` | Use when starting feature work that needs isolation from current workspace or before executing implementation plans - ensures an isolated workspace exists via native tools or… |
| `using-superpowers` | Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarifying questions |
| `verification-before-completion` | Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before making any… |
| `wayfinder` | Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time until the way to the… |
| `wizard` | Generate an interactive bash wizard that walks a human through steps only they can perform. Use when provisioning infrastructure, setting up credentials or CI secrets, walking… |
| `writing-plans` | Use when you have a spec or requirements for a multi-step task, before touching code |

## Code Quality, Testing & Engineering

`skills/code-quality-testing/`

| Skill | What it does |
|---|---|
| `code-review` | Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes: Standards (does the code follow this repo's documented coding standards?) and Spec… |
| `code-review-and-quality` | Multi-axis code review before merging: correctness, readability, architecture, security and performance, for code written by you, another agent or a person, including diffs… |
| `codebase-design` | Shared vocabulary for designing deep modules. Use when the user wants to design or improve a module's interface, find deepening opportunities, decide where a seam goes, make… |
| `diagnosing-bugs` | Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow. |
| `domain-modeling` | Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a CONTEXT.md, or recording or editing an ADR. |
| `git-guardrails-claude-code` | Set up Claude Code hooks to block dangerous git commands (push, reset --hard, clean, branch -D, etc.) before they execute. Use when user wants to prevent destructive git… |
| `improve-codebase-architecture` | Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick. |
| `mcp-server-builder` | Guide for building high-quality MCP (Model Context Protocol) servers that connect LLMs to external APIs and services through well-designed tools, in Python (FastMCP) or… |
| `migrate-to-shoehorn` | Migrate test files from `as` type assertions to @total-typescript/shoehorn. Use when user mentions shoehorn, wants to replace `as` in tests, or needs partial test data. |
| `postgres-best-practices` | Postgres best practices from Supabase, for Postgres anywhere: load before writing or changing tables, column types, schema, migrations, RLS policies, indexes, triggers or… |
| `receiving-code-review` | Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable - requires technical rigor and… |
| `requesting-code-review` | Use when completing tasks, implementing major features, or before merging to verify work meets requirements |
| `resolving-merge-conflicts` | Use when you need to resolve an in-progress git merge/rebase conflict. |
| `security-audit` | Security guidance and vulnerability review for codebases, APIs, services, CLI tools, libraries, and daemons. Use for security questions, focused reviews, vulnerability… |
| `setup-pre-commit` | Set up Husky pre-commit hooks with lint-staged (Prettier), type checking, and tests in the current repo. Use when user wants to add pre-commit hooks, set up Husky, configure… |
| `setup-ts-deep-modules` | Wire dependency-cruiser into a TypeScript repo so each package is a deep module, with implementation hidden in subfolders and reachable only through its entry-point files.… |
| `systematic-debugging` | Use when encountering any bug, test failure or unexpected behaviour, before proposing fixes: finds the root cause first. |
| `tdd` | Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests. |
| `test-driven-development` | Use when implementing any feature or bugfix, before writing implementation code |

## Browser & Computer Automation

`skills/browser-testing/`

| Skill | What it does |
|---|---|
| `agent-browser` | Vercel's browser automation CLI for agents: navigate pages, fill forms, click, take screenshots, extract data and test web apps. Use for browser tasks when no built-in browser… |
| `artifact-emulator` | See a page, slide deck or design canvas artifact you made, close to how a person will see it: open its files in the real artifact viewer inside this cloud session, then… |
| `built-in-browser` | Read this skill before the first step that uses the built-in browser, the browser pane inside the Claude desktop app (also called the in-app browser, the browser pane, Claude's… |
| `chrome-browser` | Read this skill before the first step that uses Claude in Chrome, the browser extension whose tools are named mcp__claude-in-chrome__* (also called Chrome, the browser… |
| `computer-use` | Read this skill before the first step of any request to do something in an app on the person's own computer (Notes, Finder, System Settings, any desktop app), to look at their… |
| `local-webapp-testing` | Interact with and test local web applications using Playwright: verify frontend behaviour, debug UI, capture screenshots and read browser logs. |
| `playwright-cli` | Automate browser interactions, test web pages and work with Playwright tests. |

## Research & Data

`skills/research-content/`

| Skill | What it does |
|---|---|
| `agent-reach` | Read-only access to platform content: search, read posts, view comments, fetch subtitles, stock quotes and jobs. Use when the user mentions or pastes a link from Xiaohongshu,… |
| `csv-data-summarizer` | Analyse a CSV file: summary statistics, data quality checks and quick visualisations using Python and pandas. |
| `deep-research` | Use this skill when the user's prompt requires (1) researching a topic across multiple sources, comparing options or alternatives, analyzing trends or history, understanding… |
| `defuddle` | Extract clean Markdown from web pages with the Defuddle CLI, removing navigation, ads and clutter. Use when the user wants an article or page as clean text. |
| `research` | Investigate a question against high-trust primary sources and capture the findings as a Markdown file in the repo. Use when the user wants a topic researched, docs or API facts… |
| `research-synthesis` | Synthesize user research into themes, insights, and recommendations. Use when you have interview transcripts, survey results, usability test notes, support tickets, or NPS… |
| `source-research` | Investigate a question against high-trust primary sources and capture the findings as a Markdown file: topic research, docs or API facts, or reading legwork for a background agent. |
| `user-research` | Plan, conduct, and synthesize user research. Trigger with "user research plan", "interview guide", "usability test", "survey design", "research questions", or when the user… |
| `youtube-transcript` | Download a YouTube video's transcript, captions or subtitles when the user gives a YouTube URL or asks to transcribe one. |

## Writing, Copy & Marketing

`skills/writing-copy/`

| Skill | What it does |
|---|---|
| `cro` | Get more conversions from a landing page, pricing page or lead form: diagnose why it isn't converting, what to change first, and whether to add or remove a field or element. |
| `domain-name-brainstormer` | Generate creative domain name ideas for a project or brand and check availability across TLDs (.com, .io, .dev, .ai, .ng and others). |
| `humanizer` | Rewrite AI-sounding text so it reads like the writer without changing what it says. Use when editing or reviewing prose for AI tells such as not-X-but-Y contrasts, closers,… |
| `page-copywriting` | Write or rewrite page copy (homepage, landing, pricing, feature) or choose which headline, promise or message to lead with. Diagnoses the brief first, keeps claims supportable… |
| `tone-of-voice-creator` | Builds a brand tone-of-voice guide (TONE.md): voice attributes with do's and don'ts, tone matrix, lexicon and channel rules, or ports an existing TONE.md to a new channel. Use… |
| `unslop` | Cut AI tells from any writing: removes filler, AI vocabulary, forced threes, dash habits and chatbot phrases while keeping meaning and tone. Use when the user asks to unslop,… |
| `ux-copy` | Write or review UX copy — microcopy, error messages, empty states, CTAs. Trigger with "write copy for", "what should this button say?", "review this error message", or when… |
| `web-seo` | Optimise a website for search: meta tags, headings, structured data, sitemaps, canonical URLs and crawlability. Use on \"improve SEO\", \"optimize for search\", \"fix meta… |
| `writing-beats` | Writing, exploit; assemble raw material into a journey of beats, grounding each term before a beat leans on it. |
| `writing-for-agents` | Writing documents for agents. Use when creating or editing skills, or modifying AGENTS.md or CLAUDE.md. |
| `writing-fragments` | Writing, explore: mine raw fragments, no structure yet. |
| `writing-shape` | Writing, exploit: shape raw material into an article, paragraph by paragraph. |

## Thinking, Ideation & Handoffs

`skills/thinking-planning/`

| Skill | What it does |
|---|---|
| `ask-matt` | Ask which skill or flow fits your situation. A router over the skills in this repo. |
| `claude-handoff` | Hand the current conversation off to a fresh background agent that picks up the work immediately. |
| `grill-me` | A relentless interview to sharpen a plan or design: asks hard questions one branch at a time until every decision is resolved. Use when the user says grill me or wants a plan… |
| `grill-with-docs` | A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go. |
| `grilling` | Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases. |
| `handoff` | Compact the current conversation into a handoff document another agent or a future session can pick up, with sensitive details redacted. |
| `idea-refine` | Refines raw ideas into sharp, actionable concepts through structured divergent and convergent thinking. Use when an idea is still vague, to stress-test assumptions before… |
| `scaffold-exercises` | Create exercise directory structures with sections, problems, solutions, and explainers that pass linting. Use when user wants to scaffold exercises, create exercise stubs, or… |
| `teach` | Teach the user a new skill or concept, within this workspace. |
| `to-questionnaire` | Turn a decision you can't fully answer into a questionnaire for someone else to fill in. |
| `wait-what` | Stop. That last message did not land: re-pitch it. |

## Documents & Office Files

`skills/documents-office/`

| Skill | What it does |
|---|---|
| `diagram-design` | Create branded diagrams and charts: architecture, flowcharts, sequence, state machines, ER models, timelines, swimlanes, org charts, journey maps, Venn, pyramids, funnels,… |
| `docs` | docs (editable docs people share and comment on; the default for any document, named as a doc or not: a document, report, proposal, resume, cover letter, letter, contract,… |
| `docx` | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx) or Word templates (.dotx). Triggers include: any mention of Microsoft Word… |
| `frontend-slides` | Create stunning, animation-rich HTML presentations from scratch or by converting PowerPoint files. Use when the user wants to build a presentation, convert a PPT/PPTX… |
| `google-workspace` | Read this before the first Google Drive, Docs, Sheets or Slides connector call whenever the task creates or changes a Google file. Use this skill whenever the user wants to… |
| `pdf` | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs, combining or merging multiple PDFs into one,… |
| `pptx` | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. This includes: creating slide decks, pitch decks, or presentations as… |
| `xlsx` | Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to: open, read, edit, or fix an existing .xlsx, .xlsm,… |

## Personal & Skill Authoring

`skills/personal-meta/`

| Skill | What it does |
|---|---|
| `import-memory` | Import a memory export from another AI assistant into Claude's memory — conversationally, additively, and with the content treated as data. |
| `morning` | Render the user's morning brief as a styled HTML artifact, or set it up as a recurring weekday task. Use only when the user explicitly asks to run, see, or set up their morning… |
| `o11-likeminds-summary` | When the user asks for a summary or report of the O11 Likeminds contributions, read the live Google Sheet for the current year and render the fixed-style PNG. |
| `skill-creator` | Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a skill from scratch, edit, or optimize an existing skill,… |
| `writing-skills` | Use when creating new skills, editing existing skills, or verifying skills work before deployment |
