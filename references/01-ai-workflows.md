# 01 — AI Coding Workflows, Memory & Production Hardening

## 1. Persistent Project Memory (`CLAUDE.md` / `AGENTS.md`)
AI agents are stateless across chats and drop earlier architectural decisions during context compaction.
- Maintain a root `CLAUDE.md` or `AGENTS.md` with four mandatory sections:
  1. `## Project` — what the product does (1–2 lines)
  2. `## Stack` — framework, DB, auth, hosting, test runner
  3. `## Decisions` — auth TTLs, hashing algo, API conventions, design system rules
  4. `## Done` — implemented subsystems & exact file paths
- **Hard rule:** Read root memory *before* creating a new module (prevents duplicate `src/login-v2/login.ts`). Update `Decisions` and `Done` after every feature.

## 2. Root-Cause-First Debugging (`"Code mat badal"`)
Never accept blind `"Fix the error"` or `"Make all tests pass"` shortcuts.
- Freeze edits when an error appears or repeats.
- Trace the failing symbol, route, or stack frame and report the exact root cause first.
- **Forbidden shortcuts:**
  - Never delete, skip, or weaken failing tests to report `0 failures`.
  - Never truncate/drop/purge user records to make a slow page look fast.
  - Never echo blind agreement without inspecting `git diff` and running the intact test suite.

## 3. Minimal Diff Discipline & Context-Isolated Review
- **Minimal code (`ponytail`):** Prefer native primitives (e.g., native `<input type="date">` in ~10 lines over a 32-line custom popover/calendar) unless requirements genuinely demand custom behavior.
- **Fresh-context review (`egm`):** Have an agent/pass that has *not* seen the chat history read only the spec or diff (`design-*.md`) and hunt for edge cases (past dates, empty states, null inputs, auth bypass, double submit).
- **Use exact prompts, not vague adjectives:** Replace `"make it premium"` with concrete directives:
  1. Visual hierarchy
  2. 12-column grid
  3. Type scale
  4. One accent color
  5. WebGL hero (when brief fits)
  6. Staggered reveal
  7. Scroll-linked motion
  8. Micro-interactions
  For landing pages: colour blocking, oversized type, depth layering, 3D product render (if relevant), scroll parallax, cinematic lighting.

## 4. Friendly, Safe Error Pages (3 Mandatory Elements)
Never trap users on `"Something went wrong"` or infinite `"Loading..."` (risk: triple payment charges). Always display:
1. **What is happening:** e.g., `"We are verifying your payment with your bank."`
2. **What to do right now:** e.g., `"Do not pay again."`
3. **Reference ID:** traceable correlation ID so support/logs find the exact attempt immediately.

## 5. 16 Launch-Readiness Checks (4 Core Questions)
| Question | Checks |
|---|---|
| **Q1. If attacked?** | (1) MFA/2FA login, (2) DB Row Level Security (`auth.uid() = user_id`), (3) HMAC webhook signature verification, (4) `npm audit` / `pip-audit` clean |
| **Q2. If thousands arrive?** | (5) CDN for static assets, (6) B-tree/composite DB indexes, (7) Route-based code splitting, (8) Connection pooling (PgBouncer / Supavisor / RDS Proxy) |
| **Q3. If a user gets stuck?** | (9) Inline field-level validation with fix hints, (10) Explicit async toast (`Saving... -> Saved`), (11) Undo / soft-delete recovery, (12) Accessible dark mode toggle |
| **Q4. If something breaks?** | (13) Error tracking (Sentry/equivalent), (14) Structured logs (no PII/secrets), (15) Staging environment parity, (16) Verified backups + rollback plan |

## 6. 5-Pillar Production Hardening Backlog
- **Fast:** Redis caching · Debounce search (150–300ms) · Lazy-load images · Paginate results
- **Beautiful:** Skeleton loaders · Optimistic UI · Responsive 360–1440px · Actionable empty states
- **Secure:** Argon2id password hashing · Server-only API keys · Server RBAC · Parameterized SQL · Rate limiting
- **Scale:** Load balancer · Background queues · Circuit breakers · Idempotency keys
- **Reliable:** Automatic off-site backups · Explicit timeouts on every outbound API · Automatic rollback

## 7. Advanced Production Hardening Prompts (Enterprise Tier)
Apply when risk/scale warrants:
- **Security:** WAF + DDoS at edge · SSRF IP allowlist (block `169.254.169.254`, `127.0.0.1`, private CIDRs) · Field-level encryption · mTLS between internal services · Expiring signed URLs · Single generic login error (prevents account enumeration) · Logged-in devices revocation UI · Admin access gateway · Egress restrictions · Tamper-proof audit log · SAST + SBOM in CI · DAST on staging · Strict CORS allowlist · Webhook timestamp + `event_id` replay protection · Log secret redaction.
- **Reliability & Scale:** Multi-region failover · Per-tenant quotas · Cache stampede singleflight · Priority job queues · Event streaming · Automated cold-data archival · Service discovery · Isolated worker pools (bulkhead) · Materialized views · Transactional outbox · Saga compensations · `/v1` `/v2` API versioning · Request coalescing · CDC pipelines · BFF for web/mobile · Graceful degradation · Expand-contract migrations · Synthetic monitoring · DR drills · Queue lag alerts · Nightly reconciliation.
- **Power-User UX:** `Ctrl+K` command palette · Guided onboarding tour · Progressive disclosure for advanced settings.
- **Speed:** CWV CI budgets (`LCP <= 2.5s`) · `fetchpriority="high"` on LCP hero · Strip unused JS/CSS · Enable HTTP/3.
