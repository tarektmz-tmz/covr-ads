# Reel engine (faceless story reels, 1080x1920, 30 fps)

Copied from the session scratchpad on 8 Dec 2026 so it survives a new session. The code has the scratchpad path hard-coded:
`SCR = /tmp/claude-0/-home-user-covr-ads/93189403-61cd-525a-9f96-95f43a011838/scratchpad/` (story.py and ref2/lib.py `D`).
In a new session, either recreate that folder or change `SCR` / `D` to the new scratchpad.

Restore layout under SCR:
- `st/` <- `reels/engine/st/*.py` (story.py engine, cmpr.py, cmpx.py, saros.py, bbd.py, sfx.py)
- `ref2/` <- `reels/engine/ref2/*` (lib.py, oswald.ttf, logos, bg.jpg)
- `sky/wm.png` <- `reels/engine/sky/wm.png`
- `cmpr/sub.png`, `cmpr/dj.png` <- `reels/engine/cmpr/`
- `cmp3/*.png` <- `reels/engine/cmp3/` (store photos: rootbeer, seadweller, landdweller, skyoy, skyjub, daytona, daydate)

Python needs: pillow, numpy, scipy; ffmpeg. Fonts: Oswald (ref2/oswald.ttf), DejaVu.
Backgrounds: `reels/backgrounds/rolex/*.jpg` (absolute path /home/user/covr-ads/...).
