# 09 — SaaS Launch, Free Stack & Client Handover

## 1. 4-Step Launch Distribution Ladder (`LAUNCH.md` — 45 Platforms)
Never treat one tweet as a product launch. Climb all four tiers sequentially:

| Tier | Platforms (Examples) | Rule |
|---|---|---|
| **1. Communities** (9) | Reddit, Hacker News (`Show HN`), X, Indie Hackers | Read self-promo rules. Write a **builder story**, never drop bare links. Let `Show HN` users try the app immediately without a forced signup wall. |
| **2. Launch Sites** (12) | Fazier, Peerlist, DevHunt, MicroLaunch, BetaList | Expect 1-day spike + decay. Note: **BetaList is paid** (refund only on rejection). |
| **3. Directories** (16) | AlternativeTo, SaaSHub, StackShare + AI directories | Captures evergreen `"<incumbent> alternative"` Google search intent. |
| **4. Review Sites** (8) | G2, Crunchbase, Trustpilot | Collect reviews **only from real users** (zero fake reviews) so brand searches show real trust. |

## 2. 7-Layer AI Startup Stack (Bottom-to-Top)
1. **UI Layer:** Rapid frontend scaffolding (e.g., Next.js / React + Tailwind / shadcn/ui)
2. **Engineering / Logic:** Coding agent (`agy` / Claude Code) for APIs, tests, domain logic
3. **Data & Auth:** Supabase (PostgreSQL + Auth + **RLS mandatory**)
4. **Transactional Email:** Resend (verification, resets, onboarding)
5. **Hosting & Edge:** Vercel / Cloudflare Pages (server-side env secrets)
6. **Billing:** Stripe / Razorpay (webhook-verified entitlements, never trust client totals)
7. **Security Gate:** Automated security audit (`solvrik_audit.py` + `npm audit` + RLS/webhook tests)

*(Mobile+Web free starter note: React Native for iOS/Android, Next.js for Web, Socket.io/WebSocket for live chat, Render for free backend worker, GitHub for source control.)*

## 3. Finding Genuine Free Tiers (`free-for-dev`)
Reference `https://github.com/ripienaar/free-for-dev` with a structured comparison table:
`Tool | Free Tier Includes | Free Limit | First Paid Trigger`
- Exclude fake free trials requiring credit cards.
- **Setup rule:** Start with only **3 essentials** (hosting, database, auth), turn on **billing/usage alerts**, and check pricing pages before signing up.

## 4. Client Website Ownership & 6-Step Handover SOP
Never hand over only a live URL — avoid developer lock-in completely.
1. **Transfer Ownership (3/3 in client accounts):** Domain, Hosting, Paid Services — never keep in personal dev accounts.
2. **Share Full Access:** Admin login, CMS access, and operational creds via secure vault.
3. **Screen-Recorded Tutorials:** Short clip per task (`Update text`, `Change images`, `Manage products`, `Check enquiries`).
4. **Deliver `handover.zip`:**
   - `source-code.zip`
   - `database-backup.sql`
   - `documentation.pdf` (architecture + non-secret credentials map + ops guide)
   - `deployment-notes.md` (env vars list, build/deploy steps)
5. **Disclose Recurring Costs:** Domain renewal, hosting, email, and paid integrations.
6. **Live QA + Written Sign-Off:** End-to-end production test + written client confirmation (`Access received` + `Deliverables met` + `Signature`).

## 5. Ethical Conversion & Brand Principles
- **Anchor effect:** Present premium/full tier clearly beside standard tier so fair pricing is easy to evaluate.
- **Genuine deadlines only:** Never fake countdown timers.
- **Authority & real proof:** Real portfolio, real customer quotes (with permission), never invented metrics or stock facades.
- **Value over feature lists:** Show how the customer sees themselves benefiting.
