---
name: solvrik
description: >-
  Production engineering, UI/UX craft, motion design, web performance, security,
  database, system design, 3D/game rendering, and SaaS launch intelligence distilled
  from 162 curated developer playbooks. Use alongside gravitas on any non-trivial
  software, website, app, API, 3D, or launch task so output avoids AI slop, scales
  cleanly, stays secure, and ships with proof.
---

# SOLVRIK — Craft, Hardening & Launch Intelligence

SOLVRIK turns generic AI coding output into **high-craft, secure, fast, launch-ready software**. It pairs directly with **`gravitas`** (reliability runtime: ground -> scope -> verify -> `VERDICT: PASS/FAIL`) and reuses already-installed companion skills in `~/.agents/skills/` before writing code from scratch.

> **Core rule:** Never ask the model for vague adjectives (`"make it premium"`, `"make it realistic"`, `"make it scalable"`, `"fix the error"`). Load the matching module below and apply exact tokens, formulas, security controls, and checks.

---

## 1. Progressive Module Router

Load **only** the 1–2 reference files needed for the active task:

| Task / Domain | Load Reference | Also Reuse Installed Skill (if present) |
|---|---|---|
| Prompting, debugging, `CLAUDE.md`/`AGENTS.md`, production hardening | [01-ai-workflows.md](./references/01-ai-workflows.md) | `gravitas`, `ponytail`, `egm` / `egm-review` |
| Web/mobile UI, palettes, typography, spacing, nav, forms, modals, dark mode | [02-ui-design-systems.md](./references/02-ui-design-systems.md) | `ui-ux-pro-max`, `frontend-design`, `unslop`, `antialgorithm`, `canvas-design` |
| Animations, springs, scroll choreography, cursors, loaders, icons, success states | [03-motion-and-micro.md](./references/03-motion-and-micro.md) | `gsap-core`, `gsap-scrolltrigger`, `scrolltide-ai-studio`, `remotion-best-practices` |
| Design-to-code precision, CWV speed, Open Graph `og:*`, bundle hygiene | [04-web-perf-and-seo.md](./references/04-web-perf-and-seo.md) | `web-design-guidelines`, `modern-web-guidance` |
| Auth, RLS, API keys, rate limits, Cloudflare, DPDP Act, AI/agent security | [05-security-and-privacy.md](./references/05-security-and-privacy.md) | `gravitas` (`security-review` mode) |
| DB choice, Redis vs Memcached, caching, stampede locks, backups | [06-database-and-caching.md](./references/06-database-and-caching.md) | — |
| Scaling, load balancing, Bloom filter, idempotency, queues, OTP/SMS | [07-system-design-backend.md](./references/07-system-design-backend.md) | — |
| Three.js, WebGL, Blender `bpy`, shaders, PBR, game physics/VFX, 3D explainers | [08-game-and-3d-craft.md](./references/08-game-and-3d-craft.md) | `threejs-fundamentals`, `threejs-react-three-fiber`, `visualize`, `sprite-stacking` |
| Product launch (`LAUNCH.md`), free tiers, startup stack, client handover | [09-saas-launch-and-growth.md](./references/09-saas-launch-and-growth.md) | — |
| Full companion skills inventory (installed vs optional/paid/MCP) | [10-companion-skills.md](./references/10-companion-skills.md) | `agent-reach` |

---

## 2. Ship-Gate Checklists & Automated Audit

- **Before shipping any UI/website:** Run [anti-slop-review.md](./checklists/anti-slop-review.md).
- **Before deploying any app/SaaS/API:** Run [pre-launch-audit.md](./checklists/pre-launch-audit.md).
- **Automated static scan (zero dependencies):**
  ```bash
  python3 ~/.gemini/config/skills/solvrik/scripts/solvrik_audit.py <project-dir>
  ```
  Checks client-side secret leaks (`NEXT_PUBLIC_*` / `VITE_*` / raw keys), sensitive `robots.txt` disclosures, missing `og:*` tags, missing `prefers-reduced-motion`, risky DOM sinks (`eval`, `dangerouslySetInnerHTML`), missing `loading="lazy"`, and exposed `.env`/`.git` files.

---

## 3. Non-Negotiable Cross-Domain Invariants

1. **Root-cause first:** Never edit code, delete failing tests, or wipe DB rows just to silence an error. Diagnose why it happened first.
2. **Minimal code (`ponytail`):** Prefer native platform primitives over bloated wrapper abstractions (e.g., 10 lines over 32).
3. **No AI slop (`unslop` + `anti-slop-review`):** Zero default purple-gradient/neon SaaS templates, fake testimonials, emoji nav icons, card-inside-card nesting, or identical outer/inner radii.
4. **Measurement over adjectives:** Specify exact hex codes, spacing scales, spring params, pixel deltas, concurrency targets, and latency budgets.
5. **Fresh-context review (`egm`):** For consequential specs or diffs, review artifacts with fresh context against edge cases (past dates, empty states, auth bypass, double submit).
6. **Zero client secrets / zero DB exposure:** Server-only API keys, RLS on every public table, server-authoritative prices, idempotency keys on payments, rate limits + budget caps on AI endpoints, off-site tested backups.
7. **Reuse installed skills first:** Check [10-companion-skills.md](./references/10-companion-skills.md) and active skills before reinventing workflows or adding dependencies.
8. **Gravitas verdict:** Pair every implementation/debug/review cycle with `gravitas` invariants and close with executable evidence + `VERDICT: PASS` or `VERDICT: FAIL`.
