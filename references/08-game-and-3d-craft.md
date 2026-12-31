# 08 — 3D Rendering, Blender `bpy` & Game Craft

Never prompt `"make it realistic"` or `"make it look better"` — AI returns unlit plastic primitives. Lock gameplay/camera/geometry first, then layer explicit rendering keywords modularly.

## 1. Twelve-Keyword Real-Time Realism Pipeline (Three.js / Godot / Unity)
1. **Procedural noise:** FBM/Simplex dirt, wear, cracks on albedo & roughness.
2. **Normal maps:** Tangent-space micro-relief without extra polygons.
3. **Roughness map:** Non-uniform specular response (cloth `0.85–0.95`, plaster `0.75`, car paint `0.25`, wet puddles `0.02–0.15`).
4. **Ambient occlusion (AO):** Contact crevice darkening (SSAO/GTAO or baked under tires/props).
5. **Environment map (IBL):** HDR equirectangular skybox/cubemap reflections & ambient tint.
6. **Soft shadows:** Filtered `PCF`/`PCSS` directional shadow maps grounding objects (`z = 0`).
7. **Light shafts / Volumetric fog:** Exponential height fog + radial sun/headlight cones.
8. **Particles:** Instanced falling rain, dust, sparks, or fireflies.
9. **Screen-space / planar reflections:** Real-time puddles (`y = puddleHeight`) perturbed by ripple normals.
10. **Bloom:** Thresholded HDR fog-glow on emissive signage, lamps, and tail lights.
11. **Motion blur:** Velocity/camera `180°` shutter blur scaled by speed.
12. **ACES filmic color grade:** `ACESFilmic` tone mapping + subtle split-tone LUT preventing blown-out skies.

*(Additional street/daylight term: **Subsurface scattering** `0.2–0.4` on thin fabric canopies/leaves; **Golden hour sun** at `5°–12°` elevation.)*

## 2. Blender Python (`bpy`) Code-Only Scene Stacks
- **Nocturnal 6-Keyword Stack:** `PBR Material` (`Principled BSDF`: metallic `0.85`, roughness `0.22`, clearcoat `0.6`; glass transmission `1.0`) · `Soft Shadow` (`SUN` angle `>= 0.08 rad` or `AREA`) · `Environment Light` (dark world + practical lamps) · `Wet Reflection` (procedural puddle mask) · `Rain Particles` · `Bloom` (Blender 4.x+ Compositor `Glare` node in `FOG_GLOW` mode).
- **Architectural Town 10-Step Stack:** (1) Bevels & chamfers (`0.015–0.03m`, `segments=2–3` — zero raw 90° edges!), (2) Modular parts (windows, railings, shutters, awnings, signs, tanks), (3) Procedural shader trees (`Noise`, `Brick`, `Voronoi`), (4) Roughness variation (`0.85` matte walls, `0.35` satin metal, `0.2–0.7` worn tar), (5) Bump/normal mortar depth, (6) Sidewalk props + catenary overhead wires, (7) `ShaderNodeAmbientOcclusion`, (8) Golden-hour sun (`2°–5°`), (9) Weathering & decals, (10) Filmic color management.

## 3. Procedural Foliage, Bridges & Flight / FPS / Driving Presets
- **Organic treehouse village (10 procedural rules):**
  - *Space colonization:* grow branch splines toward scattered canopy light attractors.
  - *Bark displacement:* vertical ridged noise vertex displacement on trunks.
  - *Leaf cards:* thousands of alpha-tested curved cards oriented outward.
  - *Procedural houses:* seedable rules (never clone identical meshes).
  - *Catenary bridges:* $y(x) = a \cdot \cosh\left(\frac{x - x_0}{a}\right) + c$, planks oriented tangent by arc length.
  - *Light cookies* (dappled sun), *Wind shader*, *Blue depth fog*, *Emissive night windows/lanterns*, *Firefly particles*.
- **Flight / Terrain (6 settings):** Erosion noise (ridged multifractal) · PBR triplanar rock/worn-metal · Multi-octave Gerstner wave shader + Fresnel · Rayleigh + Mie atmospheric scattering · Raymarched volumetric clouds · Motion blur + LUT.
- **FPS Game Feel (6 layers):** PBR textures · Dynamic lighting + real-time shadows · Surface-tagged **spatial audio** (raycast dirt/steel/water footsteps) · Camera shake + FOV kick + bob · Volumetric fog + dust · Post-processing (grade, bloom, vignette).
- **Off-Road Driving (6 layers):** Detailed multi-part vehicle + instanced foliage · PBR wet mud/bark/paint · Planar puddle reflections with tire ripples · Emissive bloom · Volumetric headlight cones · Falling rain + windshield droplets + ACES grade.
- **AI Product Visuals (add 1 word at a time):** `3D raised letters` · `Brushed brass` · `Halo backlight` · `Dark stone wall` · `Blue hour` · `Depth of field`.

## 4. Battle-Tested Open-Source Game/3D Repos (Integrate, Don't Reinvent)
| Subsystem | Repository | Role |
|---|---|---|
| Physics | `https://github.com/jrouwe/JoltPhysics` | Multi-core rigid-body physics & collision |
| Terrain (Godot 4) | `https://github.com/TokisanGames/Terrain3D` | Clipmap terrain & foliage sculpting |
| VFX | `https://github.com/effekseer/Effekseer` | Cross-engine particles & combat VFX |
| Voxels (Godot) | `https://github.com/Zylann/godot_voxel` | Destructible smooth voxel terrains & caves |
| AI Navigation | `https://github.com/recastnavigation/recastnavigation` | Navmesh (`Recast`) & crowd pathfinding (`Detour`) |
