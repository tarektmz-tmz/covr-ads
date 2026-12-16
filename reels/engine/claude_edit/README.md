# "Editing videos with Claude" reel (cartoon Tarek)

Rebuild of a reference reel (owner asked 16 Dec 2026: same script, our style, cartoon face).

- `reel.html`: the whole reel. `render(t)` draws one frame. Scenes are keyed to words in the script, so a new voice only needs a new `words.txt`.
- `face.js`: cartoon Tarek (curly top, fade, full beard, black tee). Mouth moves on spoken words, and it blinks.
- `words.txt`: one line per script word: word, start, end (seconds). The current file holds PREVIEW timings (reference pace x2). For the voiced version, make the Dji Mini voice from `script.txt` (HeyGen create_speech_without_player, withTimestamps) and rewrite words.txt from the timestamps.
- Render: `node render.js` writes frames/ at 30 fps, then run ffmpeg with -framerate 30 and add the voice. NO music.
- The page expects the fonts at ../fonts/ and the AWC logo at ../../hot/awc_white.png (scratchpad layout). Adjust the paths when you run it from here.
