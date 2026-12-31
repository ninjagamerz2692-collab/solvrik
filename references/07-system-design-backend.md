# 07 — System Design, Scaling & Backend Resilience

## 1. Evidence-Driven Scaling (Skip Resume-Driven Complexity)
Never respond to `"make my app scalable"` with Kubernetes, Kafka, and 6 microservices for 12 users (often the real bottleneck is Postgres hitting default `~100` `max_connections`).
**Mandatory 4-step loop:**
1. Load test with target concurrency (e.g., `k6` / `autocannon` / `locust` at `1,000` virtual users).
2. Measure #1 bottleneck with hard numbers (`p95`/`p99` latency, error rate, CPU/RAM, active DB connections).
3. Fix **only** that bottleneck (e.g., PgBouncer / Supavisor transaction pooler).
4. Re-run the load test to verify before moving on.

## 2. Horizontal Scaling & Load Balancing
- **Horizontal > Vertical:** Avoid single massive servers (SPOF). Run `N >= 2` stateless instances behind an L7/L4 load balancer.
- **Strategy:** Prefer **`least_conn`** (Least Connections) over Round Robin whenever request durations vary.
- **Active health checks:** Expose `/healthz`; poll every `~5s` and auto-drain failing nodes.
- Remember: stateless app tiers still die if backed by one un-replicated DB.

## 3. Distributed Rate Limiting & Anti-Brute-Force
- **Never** count attempts client-side (reset on reinstall, bypassed by scripts) or in local server memory behind a load balancer.
- **Never** rely solely on IP blocking (rotating botnets make `4` tries × `10,000` IPs) or permanent hard account lockouts (DoS weapon against real users).
- **Avoid fixed-minute windows alone** (`:59` + `:00` double-burst exploit).
- **Standard:** Shared **Redis Token Bucket** (atomic Lua script) keyed by **both** `rl:acct:<id>` and `rl:ip:<ip>`:
  ```text
  tokens = min(MAX_TOKENS, tokens + floor((now - last) / REFILL_SECONDS))
  if tokens > 0: tokens -= 1; allow
  else: return HTTP 429 Too Many Requests
  ```
  - Example: `5` tokens, `+1 token / 6 min` (`360s`) turns a 4-digit PIN brute-force from `< 2s` into **`~41.7 days`**.
  - Layer **exponential backoff** (`1s -> 2s -> 4s -> 10s...`), **adaptive CAPTCHA** after `3` failures, and progressive lockouts (`1m -> 5m -> 30m`).

## 4. Instant Username Availability (Bloom Filter)
Checking 3B usernames on every keystroke overwhelms SQL, while storing 3B strings in RAM costs `~60 GB+` per server.
- Place a **Bloom Filter** (`~10 bits/item`, `~4 GB` for 3B, `~1–2%` false-positive rate, **0% false negatives**) in front of DB (e.g., RedisBloom `BF.EXISTS`):
  - Any hash bit `0` -> **definitely free** (`0` DB queries).
  - All hash bits `1` -> **maybe taken** -> confirm with indexed `SELECT 1`.
- Debounce client keystrokes (`150–300ms`), call `BF.ADD` on signup, and **always** enforce a DB `UNIQUE` constraint on final write.

## 5. Idempotency Keys & Offline-Tolerant Queues
- **Payments ("Double-tap Pay"):** Disabling buttons fails on app crash/network retries. Attach a unique **Idempotency Key** enforced with a DB `UNIQUE` constraint so sending the same request 10 times charges exactly **once**.
- **Async Event Queue (`Car First, Money Later` — FASTag model):**
  - Never block real-time critical paths on slow third-party bank/email RPCs.
  - Push immutable events `{ idempotency_key, ... }` onto a durable queue; workers retry with **exponential backoff**, sending poison messages to a **Dead Letter Queue (DLQ)**.
  - For offline/edge gates: maintain a compact local **denylist cache** synced periodically (`e.g. 10 min`) with explicit staleness-liability SLA.

## 6. Storage Cost Control (On-Demand Derivatives)
*"Do not permanently store what can be regenerated on demand."*
- Store **only the original upload** on S3/R2.
- Generate resized thumbnails (`feed`, `profile`, `chat`) **lazily on first request**, cache them, and expire unused copies via a **30-day lifecycle TTL** (rebuilds from original if needed later).

## 7. Secure OTP & Auto-Fill Architecture
- **Never** request `READ_SMS` / `RECEIVE_SMS` on Android (Play Store restricted).
- Backend generates 6-digit CSPRNG OTP -> store **only salted/HMAC hash** in Redis with `<= 5 min` TTL (`EX 300`) and max `3` attempts.
- Overwrite/invalidate previous OTP immediately on Resend.
- India: pre-register Sender ID + TRAI **DLT** template containing `"Do not share it with anyone"`.
- OS-isolated auto-fill: **Android SMS Retriever API** (11-char Base64 app hash), **SMS User Consent API** (1-tap prompt), or Web/iOS `autocomplete="one-time-code"` / `oneTimeCode`.
