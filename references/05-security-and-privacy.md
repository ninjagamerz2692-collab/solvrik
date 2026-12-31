# 05 — Security, Privacy & AI FinOps Guardrails

## 1. Five Non-Negotiable Vibe-Coded App Baselines
1. **Server-side API keys only:** Never put `sk-*` or provider keys in client JS, mobile binaries, `NEXT_PUBLIC_*`, or `VITE_*`.
2. **Argon2id password hashing:** Use Argon2id (`$argon2id$v=19$m=65536...`), never plaintext or weak hashes.
3. **Server-side RBAC:** Check identity + role on every backend route (`hidden UI button ≠ secure`).
4. **Rate limits + hard spending caps:** Per-user/IP limits + hard provider kill-switch caps (`e.g. daily cap`) so loops/bots cannot run up bills overnight.
5. **Data vs command separation:** Parameterized SQL/ORM bindings + isolate untrusted user text from LLM system instructions.

## 2. 14-Vector Security Audit Checklist (Reject Release If Any Fails)
1. Unauthenticated `/admin` routes or admin APIs
2. IDOR on `/orders/:id` or user resources (must check `resource.user_id === session.user_id`)
3. API keys exposed in client JS / network payloads
4. Client-trusted `price` / `qty` / `total` in checkout payloads (look up authoritative prices server-side)
5. Unverified payment status / download gating (verify webhook HMAC + `amount_paid === expected_amount`)
6. Non-atomic coupon redemptions (use DB transaction + unique `(user_id, coupon_id)` constraint)
7. Signup mass assignment (`"role": "admin"` — explicitly allowlist fields)
8. Unthrottled OTP/login brute force
9. Prompt injection in AI chat/support widgets
10. Stored/reflected XSS in profile inputs (escape + strict CSP)
11. Unrestricted file uploads (block `.php`/executable extensions, validate MIME + size, serve from separate domain/signed URLs)
12. Publicly readable `.env` files
13. Exposed `.git/` directory on web server or leaked Git tokens in repositories
14. Public SQL consoles or unparameterized SQL

## 3. Supabase / Postgres Row Level Security (RLS)
Frontend login ≠ database security. Direct REST queries (`/rest/v1/users`) leak every row when RLS is off.
- Check `Supabase -> Advisors -> Security` for `RLS Disabled in Public`.
- Enable RLS on **every** public table and write explicit least-privilege policies:
```sql
ALTER TABLE users ENABLE ROW LEVEL SECURITY;

CREATE POLICY "owner_select"
ON users FOR SELECT
TO authenticated
USING ((SELECT auth.uid()) = user_id);
```
- **Verify:** An unauthenticated `GET /rest/v1/<table>` with the public `anon` key returns `[]` (`0` rows).

## 4. "Hidden" Admin Panel Defense
Obscured URLs (`/x7-panel`) fail due to (1) 24/7 path scanners, (2) public **Certificate Transparency (`crt.sh`)** logs exposing subdomains like `admin.yoursite.com`, and (3) `robots.txt` `Disallow:` leaking internal paths.
- Assume every admin route is known. Enforce strong auth + RBAC + strict rate limit + mandatory 2FA + Zero-Trust/VPN/IP allowlist where applicable.
- Strip `/admin`, `/backup`, `/internal` paths from `robots.txt`.

## 5. Standard Rate-Limit Windows & Header Hygiene
- Public routes: e.g. `100 requests / 15 min`
- Auth/login routes: e.g. `5 attempts / 10 min` (`express-rate-limit` or Redis-backed distributed limiter)
- Hide framework fingerprints (`app.disable('x-powered-by')` in Express).
- Require proof of three checks on live apps: (1) private files return 403/404 externally, (2) repeated wrong logins throttle, (3) valid login works again after wait window.

## 6. Cloud IAM & Runaway Bill Prevention
- **AWS / Cloud IAM:** Humans get IAM Users; services (EC2/Lambda) get **IAM Roles** (temporary credentials + least-privilege policies). Root account stays MFA-locked and unused daily.
- **If an AI or cloud key ever touches chat, client code, or git:**
  1. Revoke/rotate immediately.
  2. Move behind server-only proxy reading from Secrets Manager / runtime env.
  3. Add per-user/IP rate limit (`e.g. 20 req/day`).
  4. Configure hard budget caps + email/webhook alerts.

## 7. Cloudflare Free-Tier Edge Setup (Every Client Site)
1. Onboard domain onto Cloudflare `$0` tier & point nameservers.
2. Enable Proxied DNS (**Orange Cloud**) so origin IP is hidden.
3. Confirm unmetered DDoS + managed WAF rules (SQLi/XSS/path traversal).
4. Set SSL/TLS to **Full (Strict)** + Always Use HTTPS + edge caching.
5. Lock origin firewall ports `80`/`443` exclusively to Cloudflare IP ranges (no direct-IP bypass).

## 8. India DPDP Act Compliance (4 Mandatory Pillars)
An `"I am 18+"` checkbox alone is NOT compliant (penalties up to ₹250 Cr under India's DPDP Act):
1. **Plain-language `/privacy-policy`:** What data, Why collected, How used/stored, Last-updated date.
2. **Notice-first explicit consent:** Unchecked-by-default affirmative consent box linked to notice; **`0` rows persisted** server-side without consent.
3. **E-commerce `/terms` + Grievance Officer:** Refund, Cancellation, Delivery policies + named Grievance Officer & direct email.
4. **Children's data (`< 18`):** Calculate age at signup; block writes and trigger **verifiable parental consent** (e.g., parent OTP/verification).

## 9. Enterprise 12-Control AI Security Framework
- **Data Protection:** 4-tier classification (`Public`, `Internal`, `Confidential`, `Highly Sensitive`) · Mandatory AI Gateway (block direct client-to-LLM calls) · Redact/mask/tokenise PII (`[PERSON_001]`, `[EMAIL_001]`, `[PHONE_001]`) with isolated Token Vault · TLS + KMS/HSM · Tenant/ACL-filtered RAG retrieval *before* prompt assembly.
- **Secrets Management:** Encrypted Secrets Manager, rotation (`v1 -> v2`), zero secrets in browsers/prompts/logs, least privilege.
- **AI Controls:** Prompt-injection detection + input/output filtering · Treat uploaded/retrieved docs strictly as untrusted data · Human-in-the-loop approval for mutating agent tools (DB write, file share, external email) · DLP blocking outbound leaks.
