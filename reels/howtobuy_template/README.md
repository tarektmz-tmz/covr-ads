# "5 steps to buy your <Model>" carousel – template

Approved 4 Dec 2026 (Day-Date 228235). Carousel = slide 1 (product card, 4:5) + how-to-buy video (4:5, ~28 s).
Example: `example/daydate_228235_howtobuy_A.mp4`.

## Rules
- Title voice says ONLY the model: "5 steps to buy your Rolex Day-Date" / "...your GMT" / "...your Submariner". No colour, dial or size.
- Opening = animated title card **A** (watch rises, slow push-in, gold shine, words pop in with the voice).
- HeyGen: at most **1 credit per watch**, and only with Tarek's OK. Put all new lines in ONE call (voice 1802f0d2ffc84b868c07e11288abca8b, speed 1.1, withTimestamps) and split them by timestamps:
  1. `5 steps to buy your <Model>.`
  2. `We will click on <Model>.`  (max 1.25 s)
  3. `Step 3: we will use the filter and choose <material/colour>. Every <...> <Model>, with the price.`  (max 5.4 s)
  Steps 1, 2, 4 and 5 reuse `voice/generic_steps.wav` and `voice/step2.wav` (no credit).
- Check every voice track with faster-whisper before posting. Real prices only (AED from the site, USD = AED / 3.6725).

## Steps (run from this folder; Playwright + ffmpeg + PIL)
1. **Record the phone** – copy `rec_watch.js` and change: collection link (`/collections/rolex-<model>`), the filter label, the filtered URL, the product link selector, and the WhatsApp prefilled text + product link. Keep the timings (they match the voice). Run `node rec_watch.js rec`. Output: `rec/f/*.jpg` + `rec/taps.json`. Check key frames.
2. **Voice** – `bash build_voice.sh title.wav click.wav step3.wav voice_full.wav 2400`
3. **Video** –
   ```
   export INTRO=2.4 MODEL='Rolex' NICK='Day-Date' REF='Ref. 228235 · 18 ct Everose gold · Slate ombré dial' WATCH=/path/watch.png
   STEPS_JSON='[[0,"SEARCH ADVANCE WATCH CO"],[2.95,"CHOOSE ROLEX"],[7.9,"CHOOSE DAY-DATE"],[9.15,"FILTER: EVEROSE GOLD"],[14.65,"OPEN THE WATCH"],[19.85,"RESERVE ON WHATSAPP"]]' \
   W=1080 H=1350 SW=470 SY=230 python3 comp3.py rec voice_full.wav raw.mp4
   bash mix_music.sh raw.mp4 mix.mp4 0.05
   MODE=A python3 intro_fx.py intro.mp4
   bash apply_intro.sh intro.mp4 mix.mp4 final.mp4 2.4
   ```
   MODEL/NICK = the two big title lines (e.g. 'Rolex' / 'GMT-Master II'). WATCH = transparent PNG from the product image.
4. **Slide 1** –
   ```
   S_NAME='Rolex Day-Date 40' S_REF='Ref. 228235 · 18 ct Everose gold · 40 mm · Slate ombré dial' S_AED='240,000' S_USD='65,351' S_IMG=/path/watch.avif python3 slide1.py
   node shot.js "$PWD" S1      # -> slide_S1.jpg
   ```
   Boxes: CONDITION "Brand new, unworn", INCLUDED (S_INCLUDED, from the product page), WARRANTY "5-year international warranty".
5. **Post** – copy both files to `reels/publish/`, push, check the raw GitHub URLs return 200, then Windsor `instagram` → `create_carousel_post` with items [slide image, video] and a caption (model · ref, material · dial, AED (≈ $), condition, "Swipe to see the 5 steps to buy it 👉", hashtags). If the call times out, check recent media before posting again.

## Files
- `rec_watch.js` – phone recorder (Day-Date example). `comp2.py`/`comp3.py` – phone mockup + title band + step chips. `band.py` – title card, title bar, chips. `intro_fx.py` – animated opening (A, B, C; A is approved). `lib.py`, `oswald.ttf`, `assets/` – fonts and logo.
- `build_voice.sh`, `mix_music.sh` (+ `music/`), `apply_intro.sh`, `slide1.py` + `shot.js`.
