# 02 — UI & Design Systems Intelligence

## 1. Palette Architecture (Restraint Beats Rainbow)
Always build hierarchy and WCAG AA contrast in **2 colors (surface + ink)** *before* adding an accent.

### A. Two-Color Hero Pairs (No Third Hue Needed)
- **Editorial Luxury / Tech Hardware:** `#790B13` (crimson burgundy) + `#FFF0DC` (warm ivory cream)
- **High-Energy Editorial / Publication:** `#F5FF00` (vibrant yellow) + `#0864E8` (cobalt blue)
- **Calm Wellness / Guide:** `#E5E8CE` (pale sage ivory) + `#789575` (forest sage)
- Differentiate primary CTA (solid foreground pill) from secondary nav CTA (`1px` outline pill, `999px` radius).

### B. 60–30–10 Mood Injection (Three-Color Rule)
- **60%:** dominant surface canvas · **30%:** typography/nav/panels · **10%:** single loud accent on actions & active states.
- **Product combos:**
  - Smartwatch: Vanilla Milk + Ink Navy + Chili Red
  - Speaker: Pine Night + Misty Sage + Tangerine
  - Dark Hardware Intensity: `#080808` + `#CDCBCA` + `#D41514`
  - Edgy Editorial: `#0002CC` + `#01000C` + `#BF032F`
  - Industrial Precision: `#929DA7` + `#17191C` + `#FF4B32`
  - Studio Pop (Dark + Gold): `#08090B` + `#F5F3EF` + `#FFC900`
  - Electrified Minimalism: `#FAF8F3` + `#08090B` + `#CDF22B`
  - Warm Editorial Travel: `#F3EEE8` + `#17645F` + `#FF6845`
- **Micro-punctuation technique:** Restrict the 3rd color to (1) typographic punctuation (trailing H1 `.`, eyebrow dash, nav dots), (2) primary CTA fill or arrow circle, and (3) one focal hero visual anchor (never random blobs).
- **High-chroma grounding:** Never combine 2+ neon/saturated colors without true black (`#000000`) anchoring typography & buttons.

### C. Golden-Angle 4-Color Formula (From 1 Brand Color)
Given one base HSB `(H, S, B)` (`H ∈ [0,360)`, `S,B ∈ [0,100]`):
- `main`: `(H, S, B)`
- `accent`: `((H - 137.5 + 360) % 360, S, 95%)` — **click-only rule:** apply ONLY to interactive elements (`<a>`, `<button>`, active CTAs).
- `light`: `(H, round(S * 0.382), 81%)` — cut saturation by `61.8%` for soft secondary surfaces.
- `dark`: `(H, S, round(B * 0.382))` — headings, body ink, borders.

### D. Dark Mode Elevation & Gradient Grain
- **Never flip light mode blindly.** In Apple-style dark mode, surfaces closer to the user (modals, popovers, sheets) use a **lighter** background than the canvas behind them to communicate Z-depth.
- **Anti-banding gradients:** Anchor blends with the darkest color, fade softly to the lightest, and add subtle film grain on top to eliminate 8-bit banding.
- **Fluted / reeded glass:** Place ribbed lens strips over photography while keeping foreground typography sharp on top.
- **Logo shape psychology:** Circles = connection, Squares = stability/trust, Triangles = power/direction.

## 2. Concentric Border Radius Geometry
Never assign the same `border-radius` to an outer container and a tightly nested child (e.g., `12px` card + `4px` padding + `12px` button looks swollen diagonally). Always include `border-width`:

```ts
export function getConcentricRadius(
  outerRadius: number,
  borderWidth: number,
  padding: number,
  desiredInnerRadius: number = outerRadius
): number {
  const gap = borderWidth + padding;
  const halfOuter = outerRadius / 2;
  if (gap <= halfOuter) return Math.max(0, outerRadius - gap); // concentric zone
  if (gap <= outerRadius) return halfOuter;                    // floor plateau (avoid 0px)
  if (gap < 2 * outerRadius) {
    const t = (gap - outerRadius) / outerRadius;
    return halfOuter + t * (desiredInnerRadius - halfOuter);   // recovery ramp
  }
  return desiredInnerRadius;                                   // independent zone
}
```

## 3. Ten Anti-AI-Slop Mobile & Dashboard Rules
1. **Left reading edge:** Left-align headings, cards, and body text; center only symmetrical heroes or empty states.
2. **Restrained palette:** Zero unrequested purple/blue/pink slop gradients.
3. **Concise headings:** 2–3 words per UI section heading (`Water today`, `Up next`); strip hype filler (`Ultimate`, `Unlock`).
4. **Two spacing tokens (dashboard discipline):** Replace 8 random gaps with 2 strict rhythm values (e.g., `24px` between items, `40px` around sections; collapse sidebars to icon rail `240px -> 96px` when needed; put primary KPI big at top-left with quick actions directly beneath).
5. **Kill nested cards:** Zero cards inside cards; separate list rows with whitespace and `1px` hairlines (`rgba(0,0,0,0.08)`).
6. **Single icon family:** One stroke weight, zero emoji icons in nav/buttons.
7. **Realistic seed data:** Never ship `User 01`, `Lorem`, `0 of 0`, or repeating `"Completed"` on every row (group logs by day).
8. **Uniform media geometry:** Same `aspect-ratio` and `border-radius` across sibling thumbnails.
9. **Keyboard-safe CTAs:** Keep submit buttons above the soft keyboard (`KeyboardAvoidingView` / `interactive-widget=resizes-content`).
10. **Full interactive state machine:** `default -> pressed -> loading -> success/error` on every button/action.

## 4. Navigation & Iconography Rules
- **3 Bottom-Bar Icon Rules:**
  1. Identical `strokeWidth` (e.g., `2px` on `24×24` viewBox) from one single icon pack.
  2. `24×24` viewBox with `2px` optical safe zone (`20×20` live box).
  3. **Filled strictly = Active tab**; all inactive tabs stay outline.
- **10 Non-Slop Mobile Nav Patterns:** Shrinks on scroll · Floating glass pill (`border-radius: 999px`) · Grows into action menu · Swipeable peer tabs · Animated state icons · Bottom-anchored search (thumb zone) · Push-over drawer · Long-press shortcuts · Collapsing editorial title (`44–56px`) · Full-screen swipe back.
- Use `NavigationRail` on tablets/wider screens rather than stretching a mobile bottom bar.

## 5. Forms, Modals & Core UX Laws
- **Tap-count rule for single-choice inputs:**
  - `2–5 options`: **Visible Radio Cards / Segmented Chips** (`1 tap` per field; shows secondary metadata like price/time). Total taps = `N + 1` (vs `2N + 1` for `<select>` dropdowns).
  - `6–15+ options`: **Type-to-filter search combobox** (never dump 20 radio buttons).
- **Confirmation modal microcopy:**
  - **Ban `Cancel / OK` and `Yes / No`.** Every button must read **`[Verb] + [Specific Object]`** (e.g., Safe: `Keep order` · Destructive: `Cancel order` / `Delete account`).
  - *"A button should answer the question, not create one."*
- **5 Essential UX Laws:** Chunking (group long numbers) · Inline validation (validate while typing) · Progressive disclosure (common settings first) · Recognition over recall (show shortcuts) · Change blindness prevention (animate state transitions).
- **10 Conversion/Commerce UX Essentials:** Sticky action bar · One primary button · Total price upfront · Live preview · Forgiving search · Icons with labels · Inline validation · Address autocomplete · Smart defaults · Recently viewed.

## 6. Four Branded Auth / Login Patterns (Skip Generic Boxes)
- Playful consumer: reactive character/mascot (`coverEyes` on password focus, `peek` on reveal).
- Mobile/fintech: passwordless phone + 6-digit `autocomplete="one-time-code"` / iOS `oneTimeCode`.
- Experiential/travel: slide-to-confirm gesture + Passkey morphing into domain artifact.
- Media/utility: shared-element button-to-app morph (CTA -> circle spinner -> full-screen home surface; zero blank loading flash).
