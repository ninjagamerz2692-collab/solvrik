# SOLVRIK Pre-Launch Production Audit Checklist

Reject production release if any **Blocker (`[!]`)** item fails.

## Security & Privacy
- [ ] `[!]` Zero API keys, DB URLs, or secrets in client bundles (`NEXT_PUBLIC_*`, `VITE_*`), git history, or logs
- [ ] `[!]` Passwords hashed with Argon2id (or modern slow KDF); MFA/2FA enabled on admin accounts
- [ ] `[!]` Every public DB table (Supabase/Postgres) has **RLS enabled** and explicit least-privilege policies (`anon` returns `[]`)
- [ ] `[!]` Every endpoint enforces server-side auth + RBAC + ownership checks (zero IDOR)
- [ ] `[!]` Checkout/pricing is 100% server-authoritative; coupons use atomic DB uniqueness; payment webhooks verify HMAC + expected amount + idempotency key
- [ ] `[!]` Mass-assignment allowlisting on signup/profile updates (client cannot set `role`, `isAdmin`, `tier`)
- [ ] `[!]` Shared Redis/edge rate limiting on auth (`<= 5 / 10 min`) and public routes (`<= 100 / 15 min`), plus AI spend caps
- [ ] `[!]` Strict CORS allowlist, SSRF IP blocklist on URL fetchers, XSS sanitization/CSP, file upload type/size checks
- [ ] `[!]` Generic login error copy (no account enumeration); framework headers hidden (`x-powered-by` off)
- [ ] `[!]` Public web root blocks `.env` and `.git/`; `robots.txt` does not list `/admin` or `/backup`
- [ ] `[!]` Cloudflare (or equivalent WAF/DDoS/Full Strict SSL) active; origin firewall locked to proxy IPs
- [ ] `[!]` India DPDP / Privacy compliance: plain `/privacy-policy`, notice-first unchecked consent (`0` pre-consent DB writes), `/terms` + Grievance Officer, verifiable parental consent for `< 18`

## Scale, Database & Reliability
- [ ] `[!]` Connection pooling configured (PgBouncer / Supavisor / RDS Proxy); hot columns indexed (`EXPLAIN ANALYZE`)
- [ ] `[ ]` Load-tested against launch concurrency target (fixed measured #1 bottleneck first)
- [ ] `[ ]` Cache-Aside with explicit TTL + write-time `DEL` invalidation + singleflight stampede lock (never cache checkout prices)
- [ ] `[ ]` Heavy tasks (email, media, PDF) pushed to async queue with exponential backoff + DLQ
- [ ] `[!]` Daily automated off-site backups configured **and** restore drill tested in staging
- [ ] `[!]` Expand-contract migrations used for live schema changes; error tracking (Sentry/equiv) + rollback plan active
- [ ] `[ ]` Explicit timeouts on every outbound HTTP/API call

## Performance, SEO & Code Health
- [ ] `[!]` Server-rendered `og:title`, `og:description`, `og:image` (absolute `https://`, `1200×630`), `og:url`, `twitter:card`
- [ ] `[ ]` CDN + Brotli (`content-encoding: br`) active; hero image `fetchpriority="high"`, off-screen `loading="lazy"` with explicit dimensions
- [ ] `[ ]` Ran `npx knip`, `npx jscpd src`, `npx madge --circular src`, bundle visualizer, and `react-scan` (cleaned dead/duplicate/cyclic code)
- [ ] `[ ]` Ran `python3 ~/.gemini/config/skills/solvrik/scripts/solvrik_audit.py <project-dir>` with `0` critical findings

## UX Recovery & Handover
- [ ] `[ ]` Inline form validation, async toast feedback, undo/soft-delete for destructive actions, 3-element safe error pages (`what's happening` + `what to do` + `reference ID`)
- [ ] `[ ]` Confirmation modals use `[Verb] + [Object]` (no `Cancel / OK`)
- [ ] `[ ]` If client project: domain/hosting/services owned by client + `handover.zip` delivered + live QA sign-off
