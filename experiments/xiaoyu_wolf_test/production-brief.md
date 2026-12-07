# Xiao Yu + Gray Wolf — 15-second clay animation test

Status: revised approved test brief, 2026-12-07. This supersedes the earlier 5-second timing brief and clarifies Xiao Yu's frozen V1.0 hood placement.

## Objective
Produce a 15-second vertical 9:16 visual/action test in handmade oil-clay stop-motion style. This is a custom technical test, not a standard-length lemo-animi final film.

## Frozen character references — authoritative
- Xiao Yu: use the user's frozen V1.0 girl character standard sheet as the exact visual source. She is a little girl with a rounded face, large dark eyes, rosy cheeks, dense sculpted brown curls, a yellow hooded raincoat and red rain boots. Preserve the original face, hair silhouette, proportions, coat cut, buttons, pockets, cuffs, boots and clay surface details. Never reinterpret her as a boy.
- **Critical hood placement:** V1.0 shows a yellow raincoat WITH an attached hood, but the hood is DOWN/resting behind her neck and shoulders. It is not a separate hat and is NOT worn over her head. Keep her entire curly hairstyle fully visible and unobstructed. Do not place any hood, cap, hat or fabric over the top of her head in any frame. The hood may be visible behind the neck as part of the coat, matching the V1.0 turnaround.
- Gray wolf: use the exact gray-wolf turnaround/expression/action sheet supplied by the user on 2026-12-07 (the 1536×1024 sheet with four full-body views across the top, five head expressions in the middle, and three poses along the bottom). Key identity: squat, sturdy gray clay wolf; pointed ears with pink inner ears; three small top tufts; thick dark eyebrows; amber eyes; large black nose; broad pale beige muzzle and cheeks; two small visible fangs; layered pale chest/belly tufts; short sturdy limbs; thick bushy tail with pale beige tip. The sheet includes the sick/tired head with a pale cloth on top and the curled lying-sick pose. This exact uploaded sheet supersedes any previously misidentified wolf reference.
- Do not redesign either character. All action/close-up assets must use the relevant frozen reference image as an image reference. Reject any generated result that changes character identity or clothing construction.

## Look and setting
- Style package: `clay` (handmade oil-clay stop motion).
- Location: a small forest path, soft warm daylight, handcrafted clay foliage and ground.
- Portrait 1080×1920.
- Eye-level camera, gentle push-in, preferably one continuous shot; no gratuitous cuts.
- Physical sculpted clay volume with visible fingerprints, pinch marks, tool marks and slightly imperfect handmade surfaces. No ink wash, watercolor, colored-pencil, flat picture-book illustration, photoreal animal, or smooth plastic/CGI look.

## Action and timing
One continuous shot, exactly 15.0 seconds, 24 fps, on twos (180 drawings):
- 0.0–4.0s (drawings 0–47): Xiao Yu walks in from the left along the forest path. Her red rain boots visibly step. The wolf is already lying sick on the right.
- 4.0–6.0s (drawings 48–71): camera gently pushes in; Xiao Yu notices the sick wolf. Her expression changes to surprise/concern.
- 6.0–9.0s (drawings 72–107): Xiao Yu stops and leans forward slightly with a concerned expression. She does not touch the wolf.
- 9.0–12.0s (drawings 108–143): the wolf slowly raises its head from the lying-sick pose and looks toward Xiao Yu. Preserve its body position on the right.
- 12.0–15.0s (drawings 144–179): they look at each other. Xiao Yu says exactly: “Oh! Are you okay?”
- End on both characters looking at each other. No title card or end card.

## Sound
- English dialogue exactly: “Oh! Are you okay?”
- Keep the line within the final beat; use the style's supported English lively/child voice if online narration is enabled. Do not add dialogue.
- Light forest ambience and restrained clay-style foley (soft footsteps and subtle movement); music must not overpower speech.
- If online voice generation is unavailable, stop and report the blocker rather than silently replacing the line with an offline voice.

## Acceptance checks
1. Xiao Yu matches the frozen V1.0 image and turnaround: face, dense curls fully visible, yellow hooded raincoat with hood DOWN behind neck (never on head), coat details, red boots and proportions.
2. Wolf matches the exact user-supplied wolf sheet: face, ear shape, tufts, amber eyes, muzzle, fangs, body build, tail and sick pose.
3. Both read as physical handmade oil clay, not ink/watercolor, picture-book illustration, photorealism or smooth plastic.
4. Spatial continuity: Xiao Yu enters from left; wolf remains on right.
5. Only the approved actions occur; no touching, water, food, hugging, additional dialogue or invented story beats.
6. Motion is pose-to-pose and continuous; no jitter, flicker, unintended swaying or scale jumps.
7. Dialogue is exact and timed to the final beat.
8. Export a true 15-second 1080×1920 MP4. Do not pad or mislabel a different duration.

## Engineering note
The upstream `init_film.py` enforces a minimum story duration of 14 seconds, so the 15-second test fits its supported duration range. Use a 15.0-second sound sheet and 180 drawings at 24 fps on twos. Do not weaken the upstream initializer's duration validation.
