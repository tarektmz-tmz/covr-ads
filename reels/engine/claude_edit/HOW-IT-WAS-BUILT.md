# How the Claude-editing reel was built (v3 = the standard)

Final: `reels/voice_queue/claude_editing_reel_9x16_v3.mp4` (1080x1920, 30 fps, 84.2 s, voice only).
Everything is in this folder. One HTML page draws every frame; Playwright screenshots it; ffmpeg adds the voice.

## 1. Script and voice
1. Write the exact script in `script.txt` (one reel = one script, no extra words).
2. Make the voice once in HeyGen (Dji Mini voice 1802f0d2ffc84b868c07e11288abca8b), `create_speech_without_player` with timestamps. 1 credit, only with the owner's OK.
3. Save the audio as `voice.wav`. Turn the timestamps into `words_voice.txt`: one line per word, `word<TAB>start<TAB>end` (seconds).
4. Before the voice exists, preview with `words.txt` (fake timings) so nothing is wasted.

## 2. Timing
- Every scene starts on a spoken word: `S.lock=at('lock')` finds that word in the word list and uses its start time.
- So a new voice only needs a new words file; all scenes move with it.
- Animations use `pr(t,start,duration)` (0→1 progress) with `ease`/`back` curves. Scenes fade out about 0.25 s before the next one.
- Reel end = last word + 1.6 s.

## 3. Layout (1080x1920, inside the Instagram safe zone x 90–990, y 230–1700)
- Background: near black `#0b0f11` with a faint grid.
- Left progress rail: x 96, y 230–1700; the mint bar fills with time.
- Captions (`#cap`): top 262, word by word, 60 px Inter; key words in mint Playfair italic inside a soft box.
- Step chip (`#chip`): left 138, top 427. Face circle (170 px) + pill "01 · Desktop app" … "11 · Feedback".
- Main scene area: roughly y 500–1500, cards `#151b1e`, rounded 30 px, soft shadow.
- AWC logo: bottom centre, top 1640, 46 px high.
- Colours: mint `#7ee0b8` (main accent), gold `#c9a45c`, dim text `#8d9a96`, red `#e5484d` only for "locked/wrong".

## 4. Watch photos
- Our own covers from `reels/publish/*_cover_9x16.jpg` (CIA gold Rolex, Deepsea valve, Daytona meteorite, Royal Oak 1972, hairspring), shown as pinned polaroids ("your taste") and as a row of reels where ours lights up ("yours").
- Never other dealers' photos. Store photos and prices only.

## 5. Tilted timeline (the "Claude edits" scene)
- 4 layers stacked in 3D: Video (bottom), Cut, Captions, Music (top).
- Each layer: 700x330 card, `transform: rotateX(48deg) rotateZ(-18deg)` inside a `perspective:1800px` box centred at (540,520).
- Layers appear on their spoken word ("cuts", "captions", "music"), then spread apart on "lays everything".
- Cut layer: grey gaps shrink to zero (the cuts). Music layer: moving mint bars. Video layer: only the text "raw take · 00:56".
- An upright face (210 px circle) sits above the stack, its top clamped at 25 px so it never hits the chip. Then "✓ Ready for your review".

## 6. The face (owner's cartoon)
Rules (owner, 16 Dec): the whole head always inside the circle, centred, never cropped. The opening face is small (head ~320 px wide, centred), then it shrinks into the corner circle and keeps talking.
- Source: owner's own images. `face/face_c.png` (closed) is the base, 600x950, white removed.
- Mouth shapes: `face/src/mouth_sheet.png` (6 mouths) → `python3 -I visemes.py <build dir>` cuts each face out, lines it up with face_c, and blends in ONLY the mouth area → `face/v_rest, v_small, v_AH, v_EE, v_OH, v_OO.png`.
- Lip-sync: for the word being spoken, take the letter at that moment: a→AH; e i y s z c x j→EE; o→OH; u w q→OO; m b p→rest (closed); f v and the rest→small. Silence = rest.
- Blinks: closed eyes from `face/src/blink_source.gif` → `python3 -I blink.py <build dir> <gif>` → `face/b_*.png` (same 6 mouths, eyes closed). Blink lasts 0.13 s, every 2.8–4.7 s.
- All 12 face images are preloaded at the bottom of the page so no frame shows a blank face.
- Sizes: corner circle 170 px (centre 223,512); circle face = head 84% of the circle height; free "big" faces 210–300 px with a mint glow and slight bob.

## 7. Fonts
- Inter (Regular to ExtraBold) for everything: system fonts at /usr/share/fonts/opentype/inter/.
- Playfair Display italic (`fonts/playfair_it.woff2`) for highlighted words.
- Oswald (`fonts/oswald.woff2`) for big numbers.
- Paths in reel.html expect the scratchpad layout (`../fonts/`, `../../hot/awc_white.png`, covers from reels/publish/). Fix them when running from this folder.

## 8. Render
1. Still check: `WORDS=words_voice.txt node stills.js 3 20.4 45` → st_<t>.jpg. Look at them.
2. Frames: `WORDS=words_voice.txt OUT=frames N=4 node render.js` (4 pages in parallel, 30 fps, ~4 min).
3. Video + voice:
   `ffmpeg -framerate 30 -i frames/f_%05d.jpg -i voice.wav -filter_complex "[1:a]apad[a]" -map 0:v -map "[a]" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest out.mp4`
4. Check: 1 frame per second contact sheet + zoom on the face (whole head in circle, mouth moving, blink visible).

## 9. Sound
- Voice only. NO music, ever (owner rule 11 Dec). No sound effects.

## Versions
- v1: two mouths (open/closed). v2: 6 mouth shapes. v3: 6 mouths + blinks (standard).
