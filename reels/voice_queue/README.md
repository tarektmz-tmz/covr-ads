# Reels waiting for Tarek's voice (HeyGen credits reset 10 Dec 2026)

Tarek approved (8 Dec) using HeyGen credits after the reset for these 5 reels, his voice only (voice 1802f0d2ffc84b868c07e11288abca8b, speed 1.1, en, withTimestamps true, tool create_speech_without_player). One call per reel. Re-check every price in Shopify before voicing; if a price changed, change the script and the builder first.

| # | Reel | Builder | Silent preview | Type |
|---|------|---------|----------------|------|
| 1 | Sky-Dweller annual calendar (Saros), 336934 blue Jubilee AED 97,000 | `st/saros.py` | `saros_silent_preview.mp4` | explainer (his reference video 8 Dec, own version) |
| 2 | Submariner 126610LN AED 59,000 vs Datejust 41 126334 slate Jubilee AED 60,000 | `st/cmpr.py` | `sub_vs_datejust_silent_preview.mp4` | sport vs classic |
| 3 | GMT-Master II Root Beer 126711CHNR vs Sea-Dweller 126603, both AED 85,000 | `st/cmpx.py rb_sd` | `rb_sd_silent_preview.mp4` | sport vs sport |
| 4 | Land-Dweller 40 127334 vs Sky-Dweller 336934 blue Oyster, both AED 89,500 | `st/cmpx.py ld_sky` | `ld_sky_silent_preview.mp4` | classic vs classic |
| 5 | Daytona 126508 white vs Day-Date 40 228238 white, both AED 210,000 (both 18 ct yellow gold, 40 mm) | `st/cmpx.py dt_dd` | `dt_dd_silent_preview.mp4` | sport vs classic |

Note #4: the Sky-Dweller is the Oyster bracelet version because that is the one at exactly AED 89,500 (Jubilee is 97,000).

## Scripts (exact text to send to HeyGen = the SCRIPT string in each builder)
1. Saros: "Most date watches can't count the days in a month. This one can. See the small windows next to the hour markers? That's the month. One is January. Twelve is December. On a normal date watch, the 30th of November rolls into the 31st, a day that doesn't exist. So you fix it by hand after every short month. Five times a year. The Sky-Dweller knows. At midnight on the 30th, the date jumps to the 1st, and the month moves from 11 to 12. Rolex calls it Saros, after an ancient eclipse cycle. Just four extra wheels added to the date mechanism. You correct it once a year, on the 1st of March. Unscrew the crown, turn the bezel to position one, and set the month and the date. Launched in 2012. Today it runs calibre 9002, with about 72 hours of power reserve. Sky-Dweller 336934, blue dial, Jubilee bracelet. 97,000 dirhams, available now in Dubai. How many times a year do you fix your date?"
2-5: see the SCRIPT / PAIRS[...]['script'] strings in `st/cmpr.py` and `st/cmpx.py`.

## Facts checked (rolex.com / Rolex newsroom)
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
