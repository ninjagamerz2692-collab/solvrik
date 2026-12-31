# SOLVRIK Anti-Slop Visual & UX Review Checklist

Audit every website, landing page, or app UI before declaring it done. Fix every unmotivated match.

## 30 Vibecoded Clichés (Flag & Replace Unless Explicitly Requested)
1. Harsh linear gradients
2. Uniform default Lucide icons without custom intent/hierarchy
3. Stark uncalibrated `#FFFFFF` flat walls (tune neutral warmth/depth deliberately)
4. Unrelated rainbow border/badge colors on one screen
5. Drop shadows on every surface
6. Repetitive 3-feature-cards-in-a-row grids
7. Emoji UI icons (`🚀 ✨ 🔥 🎁`) in nav/buttons
8. Unnecessary liquid glass / frosted blur turning text muddy
9. Overused em dashes (`—`) in generated copy
10. Repeating default `Inter` / `Geist` / `Space Grotesk` across unrelated projects
11. Colored `4px` left-stripe callout boxes everywhere
12. Fake testimonials (`"Sarah Chen"`, `"Acme"`, invented metrics)
13. Gratuitous bento grids
14. Fake macOS terminal windows (`"npx ... init"`)
15. Formulaic `"It's not X, it's Y"` copy
16. Generic checkmark bullet walls
17. Cookie-cutter 3-tier pricing tables (`$0 / $29 Popular / Custom`)
18. Missing real product demos (`"screenshot coming soon"`)
19. Excessive uniform soft corner radii (`24px+` everywhere)
20. Default purple-and-black AI SaaS palette
21. Generic spinner instead of layout-matched skeleton loaders
22. Blurred radial background orbs/blobs
23. Decorative dot-grid backgrounds
24. Sparkle (`✨`) icons on AI buttons
25. Animated `"->"` arrows on every link/button
26. Missing Terms of Service link (when collecting accounts/payments)
27. Missing Privacy Policy link
28. Hover lift/scale animations on non-interactive elements
29. Generic neon-on-black accents (unless brand/brief demands it)
30. Generic 4-pastel card palettes

## 10 Structural Craft Gates
- [ ] **Reading edge:** Left-aligned by default; center only symmetrical heroes/empty states
- [ ] **Spacing rhythm:** Strict 2-token rhythm on dashboards (`e.g. 24px` between, `40px` around)
- [ ] **No nested cards:** Zero cards inside cards; use whitespace + `1px` hairlines
- [ ] **Concentric radii:** `innerRadius = outerRadius - borderWidth - padding` (with `outerRadius/2` floor on medium gaps)
- [ ] **Single icon family:** Uniform stroke (`2px`), `24×24` box with `2px` optical safe zone, **filled = active only**
- [ ] **Tap efficiency:** `<= 5` choices use visible radio cards/chips, NOT `<select>` dropdowns
- [ ] **Explicit modal copy:** `[Verb] + [Object]` buttons (never `Cancel / OK`)
- [ ] **Dark mode depth:** Elevated layers (modals/sheets) are *brighter* than canvas behind them
- [ ] **Motion & a11y:** Keyboard-safe CTAs, visible focus, `prefers-reduced-motion` fallback, `role="status"` on loaders
- [ ] **Full state machine:** `default -> pressed -> loading -> success/error` + realistic domain seed data
