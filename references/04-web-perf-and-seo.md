# 04 — Web Performance, Precision Design-to-Code & SEO

## 1. Measurement-First Design-to-Code
Vision models recognize structure (`"a card"`), **not** exact sub-pixel spacing or hexes.
- **Anti-pattern:** `"Make it pixel perfect. Match the design exactly."`
- **Effective pattern:** Supply measured tokens before coding:
  - Exact `#RRGGBB` values (`bg`, `surface`, `ink`, `accent`)
  - Exact `font-family`, `size`, `weight`, `line-height` per level
  - Exact `gap`, `padding`, and `border-radius` in `px`/`rem`
- **Verify numerically:** Render at target viewport (Playwright/DevTools screenshot), compare against design, fix explicit deltas (`gap is 16px, should be 11px`).

## 2. Real Speed Fixes (Never Fake Fast Spinners)
Speeding up a CSS spinner leaves TTFB and blank time identical. Fix the delivery path:
1. **CDN Edge Caching:** Serve JS/CSS/fonts/images from edge PoPs with immutable cache headers (`Cache-Control: public, max-age=31536000, immutable` for hashed assets).
2. **Image Loading Split:**
   - Below-the-fold: `loading="lazy" decoding="async"` + explicit `width`/`height` (zero CLS).
   - Above-the-fold LCP hero: eager + `fetchpriority="high"`.
3. **Brotli Compression:** Verify `content-encoding: br` on HTML, CSS, JS, JSON, SVG. Enable HTTP/3 at edge when supported.
4. **Database Indexes:** Eliminate full table scans on hot `WHERE`/`JOIN`/`ORDER BY` columns:
   ```sql
   CREATE INDEX idx_users_email ON users (email);
   ```
   Verify with `EXPLAIN ANALYZE`.
5. **Core Web Vitals CI Budgets:** Gate merges on `LCP <= 2.5s`, healthy INP, and zero layout shift (`CLS <= 0.1`).

## 3. Open Graph (`og:*`) & WhatsApp/Social Link Previews
Bare URLs look like spam in WhatsApp, Discord, Slack, and iMessage. Always server-render (never client-only `useEffect`) in `<head>`:

```html
<meta property="og:type" content="website" />
<meta property="og:url" content="https://yourdomain.com/" />
<meta property="og:title" content="Brand | Clear Value Proposition" />
<meta property="og:description" content="Concise 1–2 sentence summary." />
<meta property="og:image" content="https://yourdomain.com/og-cover.jpg" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta name="twitter:card" content="summary_large_image" />
```
- **Rule:** Always use an **absolute `https://` URL** for `og:image` (`1200×630` JPG/PNG/WebP).
- **Verify:** `curl -s https://yourdomain.com | grep 'property="og:'`.

## 4. Five Pre-Launch Code Health Commands (AI-Built Apps)
AI agents keep adding helpers and packages without deleting old code. Run before launch:

```bash
# 1. Unused files, exports & dependencies
npx knip

# 2. Copy-pasted duplicate code blocks
npx jscpd src

# 3. Circular module import loops
npx madge --circular src

# 4. Bundle treemap (spot full lodash/moment bloat)
npx vite-bundle-visualizer

# 5. Live wasted React re-render profiler
npx react-scan init
```
**Remediation rules:**
- Prune dead files/deps flagged by `knip`.
- Extract duplicated logic flagged by `jscpd` into shared utilities/hooks.
- Break cyclic imports (`madge`) via shared types/interfaces.
- Replace heavy single-use libs (`lodash`, `moment`) with native JS (`Array.prototype.toSorted`, `Intl.DateTimeFormat`, subpath imports).
- Push fast-changing state (clocks, hover, scroll) down into leaf components or refs so parent grids do not re-render every frame/second.
