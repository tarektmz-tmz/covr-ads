# Reels waiting for Tarek's voice (HeyGen credits reset 10 Dec 2026)

Tarek approved (8 Dec) using HeyGen credits after the reset for these 5 reels, his voice only (voice 1802f0d2ffc84b868c07e11288abca8b, speed 1.1, en, withTimestamps true, tool create_speech_without_player). One call per reel. Re-check every price in Shopify before voicing; if a price changed, change the script and the builder first.

| # | Reel | Builder | Silent preview | Type |
|---|------|---------|----------------|------|
| 1 | Sky-Dweller annual calendar (Saros) v2, 336934 black Jubilee AED 93,000, all animated on the real store photo (date rolls, month window moves, bezel lifts and turns, crown unscrews) | `st/saros2.py` (assets `reels/engine/sky2/`) | `saros2_silent_preview.mp4` | explainer, same beats as his reference video (8 Dec). Replaces old `st/saros.py` / `saros_silent_preview.mp4` |
| 2 | Submariner 126610LN AED 59,000 vs Datejust 41 126334 slate Jubilee AED 60,000 | `st/cmpr.py` | `sub_vs_datejust_silent_preview.mp4` | sport vs classic |
| 3 | GMT-Master II Root Beer 126711CHNR vs Sea-Dweller 126603, both AED 85,000 | `st/cmpx.py rb_sd` | `rb_sd_silent_preview.mp4` | sport vs sport |
| 4 | Land-Dweller 40 127334 vs Sky-Dweller 336934 blue Oyster, both AED 89,500 | `st/cmpx.py ld_sky` | `ld_sky_silent_preview.mp4` | classic vs classic |
| 5 | Daytona 126508 white vs Day-Date 40 228238 white, both AED 210,000 (both 18 ct yellow gold, 40 mm) | `st/cmpx.py dt_dd` | `dt_dd_silent_preview.mp4` | sport vs classic |

Note #4: the Sky-Dweller is the Oyster bracelet version because that is the one at exactly AED 89,500 (Jubilee is 97,000).

## Scripts (exact text to send to HeyGen = the SCRIPT string in each builder)
1. Saros v2: "It knows November has 30 days. That red window is the month. One is January. Twelve is December. Now it's midnight on November 30th. The date jumps to one. The window moves from eleven to twelve. A simple date watch shows 31, a day that doesn't exist. It can't count the days in a month. You fix it after every short one. That's five times a year. The Sky-Dweller needs it once. The name Saros comes from an eclipse cycle. Rolex needed just four extra wheels for it. The one fix comes on March 1st. Turn the bezel to position one. Unscrew the crown. Set month and date. The bezel came first, in 2007, on the Yacht-Master II. Saros followed in 2012, with calibre 9001. 380 parts, seven patents. The Babylonians knew the cycle. Edmond Halley named it Saros. Sky-Dweller 336934, black dial, Jubilee. 93,000 dirhams, available now in Dubai. How often did you fix yours? This one? Once a year."
2-5: see the SCRIPT / PAIRS[...]['script'] strings in `st/cmpr.py` and `st/cmpx.py`.

## Facts checked (rolex.com / Rolex newsroom)
- Saros v2: calibre 9001 at launch (2012): 380 components, 7 patents (Rolex press release). Ring Command bezel first on Yacht-Master II (2007). Edmond Halley named the saros cycle. 336934 black Jubilee AED 93,000 (Shopify 7308202672199, checked 8 Dec).
- Sky-Dweller: Saros annual calendar = 2 gear ratios + 4 wheels added to the instantaneous date; one correction a year (1 March); launched 2012 with calibre 9001; 336934 now calibre 9002, ~72 h, 42 mm, 100 m. Ring Command bezel first used on Yacht-Master II (2007).
- 126711CHNR: 40 mm, Everose Rolesor, calibre 3285, ~70 h. 126603: 43 mm, yellow Rolesor, calibre 3235, 1,220 m, helium escape valve.
- 127334: Land-Dweller 40, white Rolesor, fluted bezel, Flat Jubilee (new 2025), calibre 7135, 5 Hz, Dynapulse escapement, ~66 h, 100 m.
- 126508: 40 mm 18 ct yellow gold, calibre 4131, ~72 h. 228238: Day-Date 40, 18 ct yellow gold, calibre 3255, ~70 h, President bracelet.
- 126610LN / 126334: both calibre 3235, ~70 h, 41 mm.

## Steps per reel (after the voice)
1. Engine: copy `reels/engine/*` into the scratchpad (`st/`, `ref2/`, `sky/wm.png`, `cmpr/`), store photos into `scratchpad/cmp3/` (Shopify featured images, crop to bbox, png), see `reels/engine/README.md`.
2. HeyGen voice -> save `st/<name>/voice.wav` + `st/<name>/words.txt` (one line per word: `word start end`, from the timestamps; check against the script).
3. Render: `python3 st/<builder> [pair] out.mp4 - st/<name>/voice.wav`. Check stills, music with reels/tools/mix_music.sh VOL 0.05.
4. Make the 9:16 cover (his hook, boutique background, round Rolex logo, nothing else), caption, commit to branch claude/amazing-archimedes-nqhbup reels/publish/, then queue posting (09:00 Dubai reel slot, 2 h gap from cards).

Saros v2 render: `python3 st/saros2.py out.mp4 - st/saros2/voice.wav` (words from `st/saros2/words.txt`). Assets go to `SCR/sky2/` (w.png, base.png, red_spr.png, digits.py, ym.png); Datejust photo `SCR/cmpr/dj.png`.

## Blue hairspring explainer (16 Dec 2026), waiting for Tarek's OK on 1 HeyGen credit
- Reference: his video 16 Dec (Explorer II 226570, calibre 3285, why the hairspring is blue). Our wording, same beats.
- Builder `reels/engine/hs/hs.py` (copy to SCR/hs/, needs ref2/, dayt/_helpers.py, dayt/_main.py, sky/wm.png). Script `reels/engine/hs/script.txt`. Silent preview `hairspring_silent_preview.mp4` (estimated timings).
- Watch: Explorer II 226570 white dial AED 45,000 (Shopify 7307817615431, checked 16 Dec). Background rolex_05_wave_wall.
- After the voice: words.txt from the HeyGen timestamps into SCR/hs/, then `AUDIO=SCR/hs/voice.wav python3 hs.py out.mp4`. No music.
