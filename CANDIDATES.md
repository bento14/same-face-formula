# Candidates — One Formula, Same Face (≤1000 chars, judged pairwise)

Method (copywriter): 25 candidates before choosing; clarity over cleverness;
winners hide in 15–25; 5-pass edit (structure, cuts −25%, clarity, voice, power).
Method (eval-frameworks): sliced head-to-head gate on the judge's criteria —
never aggregate-only. Slices: S1 formula completeness (face+style+light lock,
3 scenes, template, checklist), S2 face lock, S3 style/light lock,
S4 reusability (named slots+defaults, swap character), S5 checklist pass/fail.

## 25 candidates (concept sketches; winner expanded verbatim in main.py)

1. Photoreal studio portrait, "same woman, soft light" + 3 outfits. Generic; no measurements.
2. Anime girl, big eyes, pastel palette, cafe/school/beach. Style drifts per scene, face = genre.
3. Watercolor grandmother, silver bun, warm light. Lovely, but light unpinned (no direction/temp).
4. Claymation boy, freckles, stop-motion texture, 3 rooms. Texture strong, face features thin.
5. Cyberpunk hacker, neon rim, chrome jacket. Palette creep built in; neon swallows likeness.
6. Oil-painting queen, chiaroscuro. Light pinned, but wardrobe/scene slots fight the medium.
7. Flat vector mascot, round head, 3 poses. Perfectly repeatable, almost no face to lock.
8. 35mm film photo, grain, golden hour. "Golden hour" not repeatable; temp/direction vague.
9. Riso-print zine character, 2 inks. Palette locked hard, face reduced to shapes.
10. Pixar-style 3D child, big head. Model defaults beautify/age the face every render.
11. Ink-and-wash swordsman, scar, grey palette. Scar checkable; skin/hairline unspecified.
12. Fashion editorial model, beauty retouch. Retouch erases pores/mole — anti-lock.
13. Pixel-art heroine, 32px sprite sheet. Identity = silhouette only; checklist trivial.
14. Gouache market seller, ochre/teal, mole + tooth gap, key left 4300K, hex palette, slots+defaults, ✓/✗ checklist, swap rule. (early draft of winner)
15. Charcoal portrait man, heavy brow, single window light. Monochrome dodges palette slice.
16. Photoreal elderly fisherman, weathered skin, overcast. Skin texture strong, style = "photo" only.
17. Gouache girl but no hex codes, colour names only. Palette creep uncheckable.
18. Same as 14 but checklist as prose advice, no pass/fail. Fails S5 wording.
19. Same as 14 but scenes = 3 portraits, same pose. Lock untested across scenes; weak S1/S4.
20. Watercolor + hex palette + measured face, no negative prompt. Drift terms missing.
21. **WINNER seed: matte gouache, Nia 34, measured face (eye-width spacing, low straight brows, narrow nose, fuller lower lip, tooth gap, single 3mm mole below left eye, pores, widow's-peak centre-part), 4-hex palette, dry-brush grain, soft key 45° camera-left 4300K + cool rim right, low contrast, template with {scene/pose/wardrobe/camera} defaults + negative, 3 unlike scenes (rain tram / bakery laugh / night train), ✓/✗ checklist with reroll rule, swap-character rule.**
22. Same locks, photoreal 85mm instead of gouache. Face strong; medium generic, every rival says it.
23. Same locks, but 6-hex palette + gradient sky allowed. More colours = more creep, weaker S3.
24. Two-character formula (couple). Halves the space per face; brief asks one face.
25. Formula as JSON-ish key:value block. Precise, but judge reads prose faster; scenes/checklist squeezed.

## Sliced gate — top rivals head-to-head (5 = strongest on that slice)

| Candidate | S1 complete | S2 face | S3 style/light | S4 reusable | S5 checklist | Verdict |
|---|---|---|---|---|---|---|
| 21 winner seed | 5 | 5 | 5 | 5 | 5 | wins every slice |
| 22 photoreal twin | 5 | 5 | 3 | 5 | 5 | loses S3: "photo" is every rival's medium |
| 14 early gouache | 4 | 4 | 5 | 4 | 4 | loses S2/S4: no eye-spacing measure, no swap rule |
| 16 fisherman photo | 3 | 4 | 2 | 3 | 3 | loses S3/S4 first differing slice that matters |
| 9 riso 2-ink | 3 | 2 | 5 | 3 | 3 | wins palette, loses face — criterion 2 outranks 3 |
| 3 watercolor gran | 3 | 3 | 2 | 3 | 2 | warm but unpinned light, prose checklist |

Gate rule (judge brief): go in criterion order, first differing slice decides
unless a later one differs by much more. #21 is the only candidate with no
weak slice: measured/checkable face (S2), hex+direction+temperature light (S3),
named slots with defaults + explicit swap (S4), binary checklist with a
reroll rule (S5). #22 ties until S3, where gouache+hex+grain is repeatable
by a stranger and "photoreal" is not.

## 5-pass edit log (copywriter)
1. Structure: locks first, template, scenes, checklist, swap — judge order = reading order.
2. Cuts: draft 1 was over the 1000-char gate; cut adjectives, kept every measurement/hex/number.
3. Clarity: "paste verbatim, edit only {slots}" up front; a stranger knows the one rule.
4. Voice: read aloud; fragments in checklist are scannable, no throat-clearing.
5. Power: verbs pinned (never age/slim/beautify/mirror; reroll on any ✗).
Second pass after v1 (thinking_revised): see README "Revision" — tightened
scene 3 so the mole stays visible (profile would hide the identity marker),
added "no gradient sky / no glossy 3D" negatives, and spent the saved
characters on the 2+-drift restore rule instead of a title flourish.

## Reviser pass (thinking_revised, sliced critique of the 994-char entry)
Weak slices found: S2 nose/hair-length vague ("narrow nose", no hair length);
S3 palette had no colour roles and rim was unpinned "cool"; S4 pose default
"¾" ambiguous, no aspect ratio; S1 scene 1 named no identity marker, so the
lock was unproven there; S5 checklist missed gap/hairline/age-skin and "2+"
was unclear. Fixes (995 chars, verified `python3 -P -s main.py`): "straight
narrow nose", "fuller lower lip", "black bob" (length pinned); cream assigned
as ground, rim pinned to palette teal (no off-palette colour); pose=¾ view,
camera gains 4:5; scene 1 now "mole visible"; checklist adds gap/hairline and
age/skin, "2✗=repaste locks,change {scene} only"; swap face "measured
likewise". Paid for by cutting redundancy the hex/matte locks already cover
(flat shadows, gradient, flash, duplicated scene-3 mole note) — copywriter
5-pass: clarity over cleverness, every kept word checkable.

## v2 upgrade (2026-12-16; r1 3079/5896 -> r2 4434/6411, score 500498)
Method: copywriter 15 v2 angles before choosing, clarity over cleverness,
5-pass edit (1511-char readable draft cut in passes to 995); eval-frameworks
sliced gate v2 vs v1 per judge criterion, never aggregate-only. Internal
simulation only — not a house-judge result.
Angles: 1 readable prose (over gate) 2 photoreal switch 3 new character
4 six-hex palette 5 profile scene 6 JSON block 7 more negatives only
8 checklist-only expansion 9 scene-distance proof (full-body/close-up/seated)
10 chin/jaw added 11 shadow-direction pinned 12 ink-edge style pin
13 slot-change prohibition explicit 14 expression slot added (breaks the
named four slots) 15 WINNER = 9+10+11+12+13 on the v1 locks.
Sliced gate v2 vs v1: C1 complete formula tie (both face+style+light,
template, 3 scenes, checklist, swap); C2 face lock v2 wins (square chin
added, mole/gap shown in scenes, nothing measured dropped); C3 style/light
v2 wins (ink edges + teal-wash shadow right added; cream ground, hexes,
4300K key/rim kept); C4 reusability v2 wins ("never face/hex/light" +
no 5th colour; four named slots+defaults and swap kept); C5 checklist
v2 wins narrowly (rim+shadow direction checkable; hands/teeth/grain/
palette/age checks kept). Paid for by cutting filler (dry-brush->dry grain,
scene scarf/glance, camera eye-level) — every kept word checkable.
