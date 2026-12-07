# Xiao Yu + Gray Wolf — 5-second clay animation test

Status: approved test brief, 2026-12-07.

## Objective
Produce a 5-second vertical 9:16 visual/action test in handmade oil-clay stop-motion style. This is a custom technical test, not a standard-length lemo-animi final film.

## Frozen character references
- Xiao Yu: use the frozen V1.0 character standard sheet. Yellow hooded raincoat, brown curly hair, rounded face, large dark eyes, small nose, rosy cheeks, red rain boots. Preserve proportions, face, hair silhouette, outfit and handmade clay fingerprints/pinch marks.
- Gray wolf: use the supplied gray-wolf character sheet. Squat plump gray clay body, pale muzzle and chest/belly, black nose, amber eyes, pink inner ears, two small fangs, fluffy tail with pale tip. Preserve proportions and material.
- Do not redesign either character. All action/close-up assets must use the relevant character sheet as image reference.

## Look and setting
- Style package: `clay` (oil-clay stop motion).
- Location: a small forest path, soft warm daylight, handcrafted clay foliage and ground.
- Portrait 1080x1920.
- Eye-level camera, gentle push-in, no gratuitous cuts.
- Visible fingerprints, pinch marks and sculpting/tool marks; avoid smooth plastic/CGI appearance.

## Action and timing
One continuous shot, 5.0 seconds, 24 fps, on twos (60 drawings):
- 0.0–1.0s (drawings 0–11): Xiao Yu walks into frame from the left; red boots visibly step along the path.
- 1.0–2.0s (drawings 12–23): camera begins a gentle push-in; Xiao Yu notices the sick gray wolf lying on the right.
- 2.0–3.5s (drawings 24–41): Xiao Yu stops, leans forward slightly, and shows a concerned expression. No idle swaying.
- 3.5–5.0s (drawings 42–59): the wolf slowly raises its head and looks at Xiao Yu. Xiao Yu says: “Oh! Are you okay?”
- End on both characters looking at each other. No title card or end card.

## Sound
- English dialogue exactly: “Oh! Are you okay?”
- Keep the line within the final beat; use the style's supported English lively/child voice if online narration is enabled. Do not add dialogue.
- Light forest ambience and restrained clay-style foley (soft footsteps, subtle movement); music should not overpower speech.
- If online voice generation is unavailable, stop and report the blocker rather than silently replacing the line with an offline voice.

## Acceptance checks
1. Xiao Yu identity matches the frozen reference (face, curls, yellow raincoat, red boots, proportions).
2. Wolf identity matches the supplied reference (gray body, pale muzzle, amber eyes, fluffy tail).
3. Both read as handmade oil clay, not smooth plastic.
4. Spatial continuity: Xiao Yu enters from left; wolf remains on right.
5. Motion is pose-to-pose and continuous; no jitter, flicker, unintended swaying or scale jumps.
6. Dialogue is exact and timed to the final beat.
7. Export a true 5-second 1080x1920 MP4; do not pad to 20 seconds or represent a 20-second template as the 5-second test.

## Engineering note
The upstream `init_film.py` enforces a minimum `--dur` of 14 seconds (20 seconds including optional bookends). The 5-second test must therefore use a separate, explicitly test-only timing path or a carefully adapted local film template/sound sheet. Do not weaken the upstream initializer's duration validation. First validate the one-shot 60-drawing timesheet and sound-sheet duration; render only the 5-second test output.
