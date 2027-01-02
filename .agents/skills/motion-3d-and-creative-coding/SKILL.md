---
name: motion-3d-and-creative-coding
description: "Designs and builds motion graphics, 2D/3D animations, kinetic typography, deterministic code-driven visual engines (frame = f(t)), Lottie/Rive/SVG/WebGL interactions, and Blender/FFmpeg render pipelines. Use for motion design, animation, 3D visuals, title sequences, and interactive visual experiences."
---

# Motion Graphics, 3D Visuals, Animation, and Creative Coding

Unifies classic animation craft (**Projects 24**) with deterministic, mathematically reproducible motion engines (**Projects 29** `frame = f(t)`) across web, broadcast, product UI, and 3D pipelines. Pair with rules [`13-design-systems-brand-and-ux`](../../rules/13-design-systems-brand-and-ux.md) and [`14-production-pipelines-and-delivery`](../../rules/14-production-pipelines-and-delivery.md).

## 1. Storyboard, Animatic & Motion Tokens First

1. **Purposeful Motion Only**: Every movement must guide eye focus, show spatial continuity/causality, or pace emotional tension—never gratuitous bouncing that slows down repeat users.
2. **Motion Token Scale**: Define consistent durations (`100–150 ms` micro-feedback, `200–320 ms` layout transitions, `450–700 ms` hero reveals) and physically grounded easing curves (fast-out, smooth-deceleration for entrances; crisp acceleration for exits).
3. **Beat-Locked Animatic**: Map exact frame/timecode beats (`t_start -> t_end`, camera/layer move, kinetic type hierarchy, audio transient/VO word sync) before building heavy shaders, 3D scenes, or keyframes.

## 2. Deterministic Code-Driven Motion (`frame = f(t)`, Projects 29 Standard)

When generating programmatic motion graphics (Canvas, SVG, WebGL/Three.js, Python/Manim, Blender Python `bpy`, Remotion, or Node worker renderers):
- **Pure Function of Time & Seed**: Compute every position, opacity, camera transform, and particle state purely from `t_k = k / fps` and an explicit PRNG `seed`. Ban unseeded `Math.random()`, `Date.now()`, or frame-rate-dependent `setInterval` accumulators so Frame `742` renders identically on any machine or re-run.
- **Anti-Repetition Variation Contract**: Check new episodes/pieces against your studio `registry.json` or variation ledger (unique seed, `>= 3/5` palette shift, new font trio, non-repeated hook type, and refreshed motion-effect combination).

## 3. Broadcast, YouTube & Social Bumpers / Stingers (`1.5s–5.0s` Motion Architecture)

- **Retention-Safe Bumper Placement**: On YouTube, Reels, TikTok, and podcasts, run a **cold-open value hook (`0–8s`) *before* any brand intro bumper**, and keep recurring intro bumpers **`1.5–3.5 seconds`** (`<= 5.0s` max for standalone broadcast IDs / mid-roll break bumpers) so viewers never bounce during slow logo reveals.
- **Frame-Accurate Alpha Stinger Transitions**: For OBS/broadcast/NLE overlay stingers, declare the exact **cut-point frame** (where opaque graphics cover `100%` of the `1920x1080` or `1080x1920` frame), export with clean **Straight (Unmatted) Alpha** (`Apple ProRes 4444` `-pix_fmt yuva444p10le` for NLEs, or `VP9 WebM` with alpha for live switchers) to prevent dark premultiplied halos, and match sonic-logo loudness to program dialog (`-14`/`-16`/`-23 LUFS`, `<= -1.0 dBTP`) so the bumper never blasts `+6 LU` louder than speech.

## 4. Web, Mobile & 3D Delivery Optimization

- **Web & App UI Motion**: Animate compositor-friendly properties (`transform`, `opacity`, `clip-path` where budgeted), honor `@media (prefers-reduced-motion: reduce)` with calm cross-fades or instant state swaps, and choose lightweight runtimes (`CSS View Transitions`, `dotLottie`, or `Rive` state machines).
- **3D & Blender Headless Automation**: Drive repeatable renders, turntable previews, lighting variants, and `glTF/GLB` (Draco/Meshopt + KTX2 texture compression) exports via `blender --background scene.blend --python render_job.py`, testing a 1-frame low-sample proof before launching full multi-hundred-frame renders.

## 5. Safety & Technical Render QC

- **Flashing content.** Avoid flashing and rapid saturated-red transitions. As a conservative production rule, allow at most three flashes in any sliding one-second window. [WCAG 2.2 SC 2.3.1](https://www.w3.org/TR/WCAG22/#three-flashes-or-below-threshold) also permits flashes below its general and red flash thresholds. Review the final render with an appropriate analysis tool and apply the distributor’s requirements.
- **Render Artifact Audit**: Check contact-sheet thumbnails (`preview_contact_sheet.png`) across key frames for text clipping, safe-zone collisions, alpha-channel haloing on stingers, banding (add subtle dither/grain on smooth 8-bit gradients), motion-blur readability, and exact frame count (`duration * fps`).

- **Practitioner Trap & Fix (`Case 16`)**: Long (`8s`) intro logos lose viewers early, Premultiplied-Alpha stingers render dark fringes, and loud bumpers startle listeners—place `1.5–3.0s` bumpers *after* a cold-open hook, export Straight Alpha (`ProRes 4444`), and drill `#58`/`#59` in [`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md).

## 6. Verification Checklist

- [ ] Every animated state is deterministic (`frame = f(t, seed)`) or respects `prefers-reduced-motion` on UI
- [ ] Bumpers/stingers obey cold-open retention timing (`1.5–3.5s`), straight-alpha export, cut-frame accuracy, and program-matched LUFS
- [ ] Checked flashing across cuts and loops, title safe zones and the project’s `4.5:1` text contrast target over moving backgrounds
- [ ] Contact sheet, exact frame count, color space tags, and audio sync verified before final sign-off
