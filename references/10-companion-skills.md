# 10 — Companion AI Skills & Tools Inventory

Before writing a complex UI, animation, 3D scene, or spec review from scratch, reuse the verified companion skills already installed in `~/.agents/skills/` (or `~/.gemini/config/skills/`).

## A. Installed Open-Source Skills (Verified & Ready)

| Skill Name | Source Repo | Use When |
|---|---|---|
| `gravitas` | Installed (`~/.agents/skills/gravitas`) | Every implementation, debug, review, or refactor needing verified `PASS/FAIL` proof |
| `qorvant` | Installed (`~/.gemini/config/skills/qorvant`) | Structured project architecture & scaffolding |
| `ponytail` | `DietrichGebert/ponytail` | Enforce minimal code / native primitives over bloat |
| `unslop` | `heydamir/unslop` | Strip AI-slop styling and refactor generic templates |
| `egm` (`egm-draft`, `egm-review`, `egm-review-loop`, `egm-brainstorm`, `egm-bootstrap`, `egm-drift-report`, `egm-resolve`, `egm-lite`) | `google/elephant-goldfish-model` | Draft specs as Elephant; review with fresh-context Goldfish agents |
| `ui-ux-pro-max` | `nextlevelbuilder/ui-ux-pro-max-skill` | UI styles, palettes, font pairings, design-system tokens |
| `frontend-design` | `anthropics/skills` | High-craft production frontend interfaces |
| `canvas-design` | `anthropics/skills` | Visual posters, graphics, PNG/PDF art |
| `web-design-guidelines` | `vercel-labs/agent-skills` | Auditing live/source UI against web interface guidelines |
| `antialgorithm` | `mankidev/antialgorithm` | Reject average creative defaults for distinctive logos/posters/UI |
| `scrolltide-ai-studio` | `scrolltide/ai-studio-skill` | Scroll films, layered parallax, self-drawing SVG paths |
| `gsap-core` (+ `gsap-scrolltrigger`, `gsap-react`, `gsap-timeline`, `gsap-plugins`, `gsap-utils`, `gsap-frameworks`, `gsap-performance`) | `greensock/gsap-skills` | Production GSAP timelines, ScrollTrigger choreography, React cleanup |
| `threejs-fundamentals` (+ 17 `threejs-*` modules) | `cloudai-x/threejs-skills` | Three.js scenes, materials, lighting, shaders, post-processing, R3F, physics |
| `visualize` | `Aaryan1524/Visualize` | Interactive 3D cutaway explainers from one-line prompts |
| `sprite-stacking` | `danielwh2/sprite-stacking` | 2.5D rotatable pixel-art sprite stacks from 4 views |
| `claude-cartoon-shorts-studio` | `zapieditor/claude-cartoon-shorts-studio` | 3D cartoon Shorts with Remotion + captions |
| `agent-reach` | `Panniantong/Agent-Reach` | External research patterns for YouTube, GitHub, Reddit & web |
| `remotion-best-practices` / `remotion-captions` / `remotion-render` | Installed (`~/.agents/skills/`) | Programmatic video builds & rendering |

## B. Optional / Skipped / Harness-Specific Tools (Do NOT Auto-Install)

| Tool Mentioned in Reels | Status | Reason |
|---|---|---|
| **Agentic Liquid Glass** | Skipped | Paid commercial skill ($19), no public free repo |
| **21st.dev Magic MCP** (`@21st-dev/magic`) | Optional | Requires user account/API key; configure manually if desired |
| **Context7 MCP** | Optional | Requires separate MCP server config |
| **Claude Code Setup** | Harness-specific | Anthropic plugin built specifically for Claude Code CLI |
| **`free-for-dev`** | Reference URL | `https://github.com/ripienaar/free-for-dev` (catalog, not a skill) |
| **CLI tools (`knip`, `jscpd`, `madge`, `vite-bundle-visualizer`, `react-scan`)** | On-demand via `npx` | Run directly during pre-launch audit (see `04-web-perf-and-seo.md`) |
