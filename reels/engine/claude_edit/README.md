# "Editing videos with Claude" reel (cartoon Tarek)

Rebuild of a reference reel (owner asked 16 Dec 2026: same script, our style, cartoon face).

- `reel.html`: the whole reel. `render(t)` draws one frame. Scenes are keyed to words in the script, so a new voice only needs a new `words.txt`.
- `face/face_c.png` + `face/face_o.png`: Tarek's own cartoon (mouth closed / open, aligned). The open mouth shows on spoken words.
- FACE RULES (owner, 16 Dec): the whole head always sits inside the circle, centred, never cropped. The opening face matches the reference size (head about 320 px wide, centred), then it shrinks into the corner circle (170 px, centre 223,512) and keeps talking there.
- `words.txt`: one line per script word: word, start, end (seconds). The current file holds PREVIEW timings (reference pace x2). For the voiced version, make the Dji Mini voice from `script.txt` (HeyGen create_speech_without_player, withTimestamps) and rewrite words.txt from the timestamps.
- Render: `node render.js` writes frames/ at 30 fps, then run ffmpeg with -framerate 30 and add the voice. NO music.
- The page expects the fonts at ../fonts/ and the AWC logo at ../../hot/awc_white.png (scratchpad layout). Adjust the paths when you run it from here.

## Done 16 Dec 2026
- Voice: Dji Mini, 1 HeyGen credit (owner OK), `voice.wav` (82.8 s), `words_voice.txt`.
- Final: reels/voice_queue/claude_editing_reel_9x16.mp4 (84.2 s, voice only, no music). Not posted.

## Mouth shapes (16 Dec, v2)
- Owner's 6 ChatGPT mouths (face/src/mouth_sheet.png: rest, small, AH, EE, OH, OO) are aligned to face_c.png and only the mouth area is blended in: `python3 -I visemes.py <build dir>` (expects <build>/vis/sheet.png and face/face_c.png) → face/v_*.png.
- reel.html picks the mouth from the letter being spoken (a→AH, e/i/y/s/z/c→EE, o→OH, u/w→OO, m/b/p→rest, others→small); silence = rest.
- Output: reels/voice_queue/claude_editing_reel_9x16_v2.mp4.
- Blink (v3): closed eyes taken from the owner's GIF (face/src/blink_source.gif, frame 30) with `python3 -I blink.py <build dir> <gif>` → face/b_*.png. reel.html blinks for 0.13 s every 2.8–4.7 s.
- Output v3: reels/voice_queue/claude_editing_reel_9x16_v3.mp4.
