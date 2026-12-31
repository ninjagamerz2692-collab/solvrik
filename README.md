# SOLVRIK

**SOLVRIK** is an open, modular AI Agent Skill for **Antigravity (`agy`)**, **Claude Code**, **Codex**, and **Cursor**. It distills practical rules, exact formulas, security baselines, motion physics, 3D look-dev pipelines, system design patterns, and launch checklists from 162 curated developer playbooks into a lean, progressive-disclosure skill system.

> Pairs cleanly with **GRAVITAS** (verification & engineering reliability runtime): `GRAVITAS` enforces *how* agents verify work; `SOLVRIK` supplies *what* high-craft, secure, scalable software looks like.

## What's Inside

```text
solvrik/
├── SKILL.md                          # Progressive router & 8 non-negotiable invariants
├── references/
│   ├── 01-ai-workflows.md            # Root-cause debugging, CLAUDE.md/AGENTS.md, 16/20/24/28 hardening gates
│   ├── 02-ui-design-systems.md       # 2/3-color & 60-30-10 palettes, golden angle (137.5°), concentric radius, UX laws
│   ├── 03-motion-and-micro.md        # Spring physics, blur morphs, 36 icon/cursor specs, loaders, success SVGs
│   ├── 04-web-perf-and-seo.md        # Exact-token design-to-code, CWV, CDN/Brotli, og:* tags, knip/jscpd/madge
│   ├── 05-security-and-privacy.md    # 14 exploit vectors, Supabase RLS, admin hardening, DPDP Act, AI/FinOps caps
│   ├── 06-database-and-caching.md    # Day-1 Postgres, Redis vs Memcached, cache-aside + stampede locks, backups
│   ├── 07-system-design-backend.md   # Load-test-first scaling, token bucket, Bloom filters, idempotency, OTP/DLQ
│   ├── 08-game-and-3d-craft.md       # PBR look-dev pipelines, bpy procedural stacks, AAA open-source engine repos
│   ├── 09-saas-launch-and-growth.md  # 45-platform launch ladder, startup stack, free-for-dev, client handover SOP
│   └── 10-companion-skills.md        # Recommended open-source companion skills & tool mapping
├── checklists/
│   ├── pre-launch-audit.md           # Single ship-gate checklist across security, scale, UX, legal, ops
│   └── anti-slop-review.md           # 30 vibecoded clichés + 10 mobile anti-slop checks
└── scripts/
    └── solvrik_audit.py              # Zero-dependency static security, SEO & UI-hygiene scanner
```

## Install

### Antigravity CLI (`agy`) / Gemini
```bash
git clone https://github.com/ninjagamerz2692-collab/solvrik.git ~/.gemini/config/skills/solvrik
```
To auto-load `solvrik` and `gravitas` on every non-trivial session, reference both in `~/.gemini/config/GEMINI.md`.

### Claude Code / Codex / Cursor (`~/.agents/skills/`)
```bash
git clone https://github.com/ninjagamerz2692-collab/solvrik.git ~/.agents/skills/solvrik
```

### Run the Static Audit Script
```bash
python3 ~/.gemini/config/skills/solvrik/scripts/solvrik_audit.py /path/to/your/app
# Optional JSON output:
python3 ~/.gemini/config/skills/solvrik/scripts/solvrik_audit.py /path/to/your/app --json
```

## Design Philosophy

- **Progressive disclosure:** `SKILL.md` stays short so only the 1–2 relevant domain files enter context per task.
- **No fluff, exact specs:** Concrete hex palettes, spring parameters, HSB math, SQL policies, HTTP status rules, and CLI checks instead of generic advice.
- **Security & privacy first:** Zero raw secrets, zero third-party copyrighted videos included in this repository. Only original synthesized engineering guidance.

## License

MIT
