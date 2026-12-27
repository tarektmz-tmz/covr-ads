# 6 Rolex that lost their value (guide reel, 27 Dec 2026)
Same template as ../retail_reel (v4). Voice: DJI Mini, voice_exact_r2.wav (0 new credits). NOT posted: Tarek must see video, cover and caption first; normal reel, never trial.
Run: TMPD=/some/tmp python3 build.py ../publish/lost_value_v1_reel_9x16.mp4 ; python3 cover.py ../publish/lost_value_v1_cover_9x16.jpg
Watch photos: store cut-outs in ../assets/retail-reel/ (lv1-lv6 + 336938). Milgauss is not in the store: cut-out from the watch-library branch used in his original reel.
Open: voice says the peaks were in 2022, his old script and caption said 2020. Air-King "today $7,600" vs our store AED 36,000 (about $9,800).
27 Dec, Tarek's changes: new cover v2 (different from the retail one, blurred Day-Date + 2 other sport models) and a "prepared list for each model" screen in the guide section. preview_guide_section_lists.mp4 = preview, new line silent (words_preview_lists.json). After his OK: record the line, splice at 38.25 s, rebuild the full video with WORDS/VOICE env.
Lists screen (names by Tarek): first Rolex, sport models, Day-Date and full gold, combinations. Proposed line: "We also have prepared lists to help you purchase your best watch."
v3 (27 Dec, CURRENT): lists screen + new line in his voice (voice_lists_line.wav, 1 credit), joined by splice.py -> voice_v3.wav + words_v3.json. python3 build.py OUT.mp4 builds v3. Files: ../publish/lost_value_v3_*.
