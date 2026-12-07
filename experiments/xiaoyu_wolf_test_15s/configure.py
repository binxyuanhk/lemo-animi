#!/usr/bin/env python3
"""Apply the approved Xiao Yu + Gray Wolf 15-second test setup to a locally initialized film folder.

Run from the repository root:
  "$PY" experiments/xiaoyu_wolf_test_15s/configure.py --film-dir xiaoyu_wolf_test_15s

This only edits the generated local tools/film.py and copies the approved production files.
It does not generate or fake the missing image assets.
"""
from __future__ import annotations
import argparse
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = ROOT / "experiments" / "xiaoyu_wolf_test_15s"

LOAD_BLOCK = r'''def load():
    """Load the single forest plate and the three approved character action sheets."""
    plates = {'wide': plate('bg_wide')}
    cells, info = {}, {}
    for prefix in ('hero_walk', 'hero_notice', 'wolf_sick_headrise'):
        c, a = sheet(prefix)
        cells.update(c)
        info.update(a)
    hero_scale = HERO_H / info['hero_notice_0']['height']
    wolf_scale = (SHORT * 0.30) / info['wolf_sick_headrise_0']['height']
    assets, _ = animi.load_tr_assets(INFO, SRC, f'{WORK}/cells')
    return dict(plates=plates, cells=cells, info=info,
                sc={'act': hero_scale, 'wolf': wolf_scale},
                ref='hero_walk', lscale={}, layers={}, env=None, assets=assets)


'''

SHOTS_BUILD_BLOCK = r'''N = P(DUR)  # 180 drawings at 15 seconds, 24 fps on twos
SHOTS = [
    dict(at=0, size='wide', name='forest_encounter', bg='wide', place='forest_path',
         view='front', k=1.0, ground=int(H * 0.82), SW=W,
         cam=[(0, W * 0.5, H * 0.5, 1.0), (N - 1, W * 0.5, H * 0.5, 1.045)]),
]


def build():
    """One continuous 15-second shot: Xiao Yu enters, notices, leans; wolf raises only its head."""
    ts = animi.Timesheet(fps=FPS, on=ON, seed=7)
    for pic in range(N):
        # 0–4s: Xiao Yu walks in from the left; wolf is already sick and lying on the right.
        if pic < 48:
            idx = (pic // 2) % 8
            hero_cell = f'hero_walk_{idx}'
            x = 135 + 5.4 * pic
            hero_idle = False
            beat = 'xiaoyu_enters'
        # 4–6s: she notices the wolf; the eight poses play once and settle.
        elif pic < 72:
            idx = min(7, (pic - 48) // 3)
            hero_cell = f'hero_notice_{idx}'
            x = 395
            hero_idle = False
            beat = 'xiaoyu_notices'
        # 6–15s: she holds a concerned lean; soft clay breathing keeps the pose alive.
        else:
            hero_cell = 'hero_notice_7'
            x = 395
            hero_idle = True
            beat = 'concerned_hold'

        # The wolf remains in its reference sick pose until 9s, then raises its head slowly.
        if pic < 108:
            wolf_cell = 'wolf_sick_headrise_0'
        else:
            wolf_cell = f"wolf_sick_headrise_{min(7, (pic - 108) // 4)}"

        live = None
        if pic >= 72:
            live = 'reviewed live hold: Xiao Yu breathes subtly, the wolf breathes, leaves move and the camera makes a slow push'
        ts.add(hero_cell, holds=ON, x=x, idle=hero_idle, beat=beat,
               wolf=wolf_cell, wolf_x=770, wolf_idle=True, wolf_jit=0.45,
               cells=[wolf_cell], live=live)
    return ts


'''

RENDER_BLOCK = r'''def render(pic, st, shots, ts, D, hero=None):
    """Render the forest plate, Xiao Yu as the hero, and the wolf as a supporting character."""
    cell, _, state = st
    cam, sh = animi.cam_at(shots, pic, W, H)
    frame = cam.plate(D['plates'][sh['bg']], par=PAR)
    draw_layers(frame, D, cam, sh, pic, front=False)
    put(frame, D, cam, cell, state.get('x', 0), sh['ground'],
        D['sc']['act'] * sh.get('k', 1.0), pic, ts, hero,
        idle=state.get('idle', False), anchor='body', sh=sh, jit=1.0)
    wolf_cell = state.get('wolf')
    if wolf_cell:
        put(frame, D, cam, wolf_cell, state.get('wolf_x', 770), sh['ground'],
            D['sc']['wolf'] * sh.get('wolf_k', 1.0), pic, ts, hero=None,
            main=False, idle=state.get('wolf_idle', True), sh=sh,
            jit=state.get('wolf_jit', 0.45), salt='gray_wolf')
    draw_layers(frame, D, cam, sh, pic, front=True)
    if sh.get('dark'):
        frame = animi.darken(frame, sh['dark'])
    return frame


'''

def replace_between(text: str, start: str, end: str, replacement: str, label: str) -> str:
    a = text.find(start)
    if a < 0:
        raise RuntimeError(f"Could not find start marker for {label}: {start!r}")
    b = text.find(end, a + len(start))
    if b < 0:
        raise RuntimeError(f"Could not find end marker for {label}: {end!r}")
    return text[:a] + replacement + text[b:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--film-dir", default="xiaoyu_wolf_test_15s")
    args = ap.parse_args()
    film = Path(args.film_dir).resolve()
    if not (film / "tools" / "film.py").is_file():
        raise SystemExit(f"Missing {film / 'tools' / 'film.py'}; run init_film.py first.")
    (film / "src").mkdir(parents=True, exist_ok=True)
    (film / "prompts").mkdir(parents=True, exist_ok=True)
    (film / "work").mkdir(parents=True, exist_ok=True)

    shutil.copy2(SPEC / "sound.json", film / "sound.json")
    shutil.copy2(SPEC / "production-plan.md", film / "production-plan.md")
    if (SPEC / "prompts").is_dir():
        for p in (SPEC / "prompts").glob("*.txt"):
            shutil.copy2(p, film / "prompts" / p.name)

    p = film / "tools" / "film.py"
    src = p.read_text(encoding="utf-8")
    src = re.sub(r"^SIZE\s*=\s*['\"][^'\"]+['\"]", "SIZE = 'portrait'", src, count=1, flags=re.M)
    src = re.sub(r"^NAME\s*=\s*['\"][^'\"]+['\"]", "NAME = 'xiaoyu_wolf_test_15s'", src, count=1, flags=re.M)
    src = re.sub(r"^STYLE_ID\s*=\s*['\"][^'\"]+['\"]", "STYLE_ID = 'clay'", src, count=1, flags=re.M)
    src = re.sub(r"^HERO_H\s*=\s*.*$", "HERO_H = int(SHORT * 0.37)", src, count=1, flags=re.M)

    src = replace_between(
        src, "def load():", "# =====================================================================================\n# 2. Shot list + timesheet",
        LOAD_BLOCK + "# =====================================================================================\n# 2. Shot list + timesheet\n",
        "load()"
    )
    src = replace_between(
        src, "N = P(DUR)", "# =====================================================================================\n# 3. Draw one drawing",
        SHOTS_BUILD_BLOCK + "# =====================================================================================\n# 3. Draw one drawing\n",
        "SHOTS + build()"
    )
    src = replace_between(
        src, "def render(pic, st, shots, ts, D, hero=None):", "def _shot_of(pic):",
        RENDER_BLOCK + "def _shot_of(pic):\n",
        "render()"
    )
    p.write_text(src, encoding="utf-8")

    print("Configured the local 15-second clay test.")
    print(f"Film folder: {film}")
    print("Copied: sound.json, production-plan.md, and prompt files.")
    print("Patched only the generated tools/film.py sections: Settings, load(), SHOTS/build(), render().")
    print("Required image assets (must be supplied before final render):")
    for name in ("bg_wide.png", "hero_walk_sheet.png", "hero_notice_sheet.png", "wolf_sick_headrise_sheet.png"):
        print(f"  src/{name}")
    print("After adding the four images: run the sheet check/slice/anchors workflow, then film.py lint and board.")
    print("A render with placeholders/missing images is only a draft and must not be delivered.")

if __name__ == "__main__":
    main()
