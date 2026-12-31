# 03 — Motion, Micro-Interactions & Transition Physics

Never ask AI simply to `"add animations"`. Specify physics, origin, timing, blur handoffs, and reduced-motion behavior explicitly.

## 1. Dynamic Island Morph + Blur Cross-Fade
- **Anti-pattern:** `transform: scale()` on a pill containing text (stretches typography).
- **Correct mechanics:**
  1. **Unified shape morph:** Animate `width`, `height`, and `border-radius` simultaneously inside an `overflow: hidden` pill container.
  2. **Underdamped spring:** Slight overshoot + settle — CSS `cubic-bezier(0.34, 1.56, 0.64, 1)` (`450–550ms`) or JS spring solver (`stiffness: 320, damping: 24, mass: 1`).
  3. **Blur content swap:** Exiting content `filter: blur(0px) -> blur(24px)` + `opacity: 1 -> 0` in `200ms`; entering content `blur(24px) -> blur(0px)` + `opacity: 0 -> 1` in `250–300ms` with fixed/centered inner wrappers (`white-space: nowrap`).
  4. **Mandatory fallback:** `@media (prefers-reduced-motion: reduce)` switches to instant swap or `150ms` opacity fade.

## 2. Ten High-Craft UI Transitions (Name Them Explicitly)
1. **Magnetic button:** Cursor attraction + extra inner-label parallax on `pointermove`, spring return on leave.
2. **Toggle squash:** Stretch thumb horizontally mid-slide (`squash & stretch`), settle back to circle.
3. **Tab pill glide:** Asymmetric spring moving leading edge faster than trailing edge (`layoutId`).
4. **Hold to confirm:** Hold `pointerdown` for `1.2s` filling destructive button L->R; drain back to `0%` on early release (provide Space/Enter or confirmation-dialog accessible equivalent).
5. **Button to progress:** Morph button -> inline `0–100%` bar -> `Saved ✓` pill.
6. **Search expand:** Shared-layout morph circular icon -> full-width bar sliding icon left.
7. **Skeleton handoff:** Match skeleton geometry 1:1 to loaded rows and cross-fade (zero hard swap / CLS).
8. **Origin-aware menu:** Set `transform-origin` to trigger corner; animate `scale` + `opacity` + subtle `blur` outward.
9. **Velocity tilt:** Rotate chart tooltip proportional to clamped horizontal scrub velocity (`vx`), spring back to `0deg`.
10. **Dark-mode wipe / number odometer / text decode / drag lift / avatar fan-out / toast stack / swipe actions / checkmark draw / carousel depth / delete collapse.**

*(General 12-technique discipline: interruptible motion, custom easing curves, responsive tap states, keyboard shortcuts, and reduced-motion fallbacks.)*

## 3. SVG Icon Motion Primitives (36 Specimens)
Match motion to the physical metaphor (bell swings from top hinge, trash lid hinges open before drop, hourglass flips after drain):
- **Path draw-on:** `stroke-dasharray` / `stroke-dashoffset` (`pathLength -> 0`) for Mute, Done, Edit.
- **Path morph:** Interpolate `<path d="...">` with matching control points (Menu/Close, Play/Pause, Light/Dark).
- **Physical hinges:** Explicit `transform-origin` on mechanical joints (Alert `50% 10%`, Delete lid bottom-right).
- **Staggered rhythm:** `animation-delay: calc(var(--i) * 120ms)` across bars/waves/typing dots.
- **Geometry:** Explicit `viewBox` (`24×24` or `32×32`), uniform stroke (`2px–2.5px`, round cap/join), 2-tone palette.

## 4. Cursor Physics Formulas (36 Specimens)
- Run in **one `requestAnimationFrame` loop** mutating refs / CSS custom properties — **never** `setState` per frame.
- Always set `pointer-events: none` on overlays. Disable on `@media (pointer: coarse)` and `prefers-reduced-motion: reduce`.
- Animate GPU-composited `transform: translate3d(x, y, 0)` (never `top`/`left`).
- **Lerp follower:** `x += (targetX - x) * 0.15; y += (targetY - y) * 0.15;`
- **Heading angle:** `Math.atan2(targetY - y, targetX - x)`
- **Radial falloff:** `const strength = Math.max(0, 1 - Math.hypot(itemX - mouseX, itemY - mouseY) / radius);`
- **Invert lens:** `mix-blend-mode: difference` circular follower over high-contrast type.
- **3D tilt:** `perspective(600px) rotateX(${-ny * 18}deg) rotateY(${nx * 18}deg)` for normalized pointer `[-0.5, 0.5]`.

## 5. Loading Animations (20 Patterns) — Match Latency Model
| Latency Model | Pattern | Implementation |
|---|---|---|
| Known feed/page structure | **Skeleton Shimmer** | `linear-gradient` `background-size: 200% 100%` animating `background-position` (`1.5s linear infinite`) |
| AI / chat streaming | **Typing Dots** | Staggered `translateY` / `scale` |
| Unknown async wait | **Spinner Arc / Spoke / Conic Ring** | SVG `stroke-dashoffset` or `conic-gradient` + radial mask rotating via `transform` |
| Measurable upload/fetch | **Percent Bar / Battery / Liquid Fill** | Bind width/`clip-path` directly to `0..100` with `font-variant-numeric: tabular-nums` |

Always attach `role="status"` + `aria-label="Loading..."` and static/gentle-fade reduced-motion fallback.

## 6. Success State Micro-Interactions (16 Pure-SVG Patterns)
Keep celebration crisp (`500–1100ms`, pure vector SVG/CSS, zero heavy GIFs):
- Save/Form: `Check Draw`, `Toast Slide`
- Checklist: `Stamp Down`, `List Cleared`
- Outbound/Email: `Plane Sent`
- E-commerce/Order: `Parcel Landed`
- Auth/Unlock: `Unlocked`, `Puzzle Fit`
- Milestones: `Confetti Pop`, `Star Trio`, `Trophy Rise`, `Flag Plant`, `Firework`, `Medal Swing`, `Level Up`, `Bullseye`

## 7. Named Motion Vocabulary (For Precise Prompts)
`Zoom through` · `Pop-in` · `Liquid transition` · `Count-up` · `Particles` · `Mask transition` · `Kinetic typography` · `Shape morph` · `Parallax` · `Glitch` · `Burst` · `Shape transition` · `Typewriter` · `Motion trail` · `Flip`.
