# Remakes of top reels (repost with a twist) — no HeyGen credits

Owner request 12 Dec 2026 (ZERO HeyGen credits, same script/voice/view, post only when all built): redo the best reels with a small twist (new backgrounds, new cover,
new layout) so they can be reposted. 2 reels a day: 09:00 queue + 20:30 Dubai remake slot.
NO music. Avatar stays in ONE corner (SIDE=right default; max 2-3 moves if ever needed).

## Recipe (one reel per day)
1. Get his original HeyGen render (free): HeyGen list_videos / get_video -> video_url (IDs in queue.json).
   Download to SCR/<id>/av.mp4.
2. Twist the source: `ffmpeg -i av.mp4 -vf "setpts=PTS/1.04,fps=30" -af atempo=1.04 src.mov`
   and `ffmpeg -i src.mov -vn -ac 1 -ar 48000 voice.wav`.
3. script.txt = what he says. Align with faster_whisper (numpy array) + difflib -> words.txt
   (`token start end` per line). Use script tokens, not whisper text (whisper hallucinates repeats).
4. Cut-out: `BOX=x0,y0,x1,y1 python3 cutout.py src.mov av` (rembg u2net_human_seg, ~2 fps) -> av/*.png.
5. scenes.py: new scenes, store watch PNGs in img/ (from Shopify), boutique backgrounds from
   reels/backgrounds/rolex (different from the original). t('word', n) = time of the n-th word (no punctuation).
6. Stills: `REEL=<dir> python3 engine.py x 1.5,8,15` -> <dir>/st_*.jpg. Check safe zone x 90-990, y 230-1700.
7. Render: `REEL=<dir> AVATAR=<dir>/av python3 engine.py out.mp4` (env SIDE, CAP_Y, TAIL).
8. Cover 9:16 (new background, new watch layout, round Rolex logo top right, his hook title).
9. Caption: new first line, same facts, price checked in Shopify, "📍 Dubai, UAE · Available now."
10. Save to reels/publish/remake_<name>_{reel_9x16.mp4,cover_9x16.jpg,caption.txt}, push, check raw URLs = 200.

Note (17 Dec): when the source is an old finished reel (he sits in a small box), rembg leaves bookshelf patches round his hair.
Use `cutout_mp.py` instead (MediaPipe selfie_multiclass_256x256.tflite from storage.googleapis.com, ~3 min per reel;
needs `pip install mediapipe` + `apt-get install libegl1 libgles2`). BiRefNet runs out of memory here.
