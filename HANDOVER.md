# HANDOVER – Advance Watch Co (23 Dec 2026, to the new chat "Advance Watch 05")

Rules: CLAUDE.md, section "STANDING RULES – Advance Watch Co" plus every "Update" after it (the last one wins). This file holds everything else.
Repo: tarektmz-tmz/covr-ads. Work branch: **claude/amazing-archimedes-nqhbup** (same repo and branch in the new chat).
Raw file base: https://raw.githubusercontent.com/tarektmz-tmz/covr-ads/claude/amazing-archimedes-nqhbup/
Old chats: 04 = session_01VAmQ1VeZJes244cGQDfrLo, main (this handover) = session_01VAmQ1Xjp8CiVKhcFJ62FDe. New main chat = session_01VAmQ1Vt3R586jE4Au4i3WU.

## 0. Today (23 Dec) in one look
- All routines already run in the new chat (see section 6). **Don't start or change routines.**
- Built today: **Pepsi 1954 reel** (Knowledge), his HeyGen voice + face, look F. Ready, queued, not posted.
- Next Knowledge in the queue: patek_japan_part1, then pepsi_1954.
- Nothing is rendering in HeyGen. All renders are done and downloaded.
- HeyGen credits: 442 of 1,389 left before the Pepsi render; it cost about 30, so about 410 left. Credits reset 10 Jan 2027. 3 custom video avatar slots left.

## 1. Brand
- **Advance Watch Co**: new Rolex, Patek Philippe and Audemars Piguet in Dubai. Website advancewatchco.ae (Shopify advance-watch.myshopify.com). Instagram @advance_watchco (9,419 followers on 23 Dec). Owner Tarek, former Rolex employee.
- Sale terms: viewing and collection in Dubai, 25% deposit to hold, release only after payment clears, no third-party pickups.
- Rolex Buying Guide: sales page advancewatchco.ae/pages/rolex-buying-guide (live since 19 Dec), paywall Whop. Every reel ends with a guide line.
- Logos: reels/remakes/assets/awc_white.png, reels/howtobuy_template/assets/awc_black.png, round Rolex logo reels/publish/awc-logo4-rolex.png.

## 2. Instagram numbers (Windsor, pulled 23 Dec)
New followers a day: 24 Nov 45 · 3 Dec 44 · 4–5 Dec 63 · 9 Dec **155** (Pepsi bezel reel) · 10 Dec 59 · 11 Dec 53 · then 19–37 a day · 21 Dec 26. Total 9,419.

**Top posts (views / reach / saves / shares):**
| Date | Post | Views | Reach | Saves | Shares | Note |
|---|---|---|---|---|---|---|
| 9 Dec | Pepsi bezel "Turn this bezel" (reel) 18162876883515088 | 256,669 | 229,239 | 1,518 | 1,108 | **best ever** |
| 3 Dec | Datejust top 5 (reel) 18099720365147035 | 147,199 | 119,149 | 789 | 980 | his face |
| 24 Nov | Airport counter (carousel) 18156252226536822 | 121,609 | 73,325 | 775 | 1,141 | his face |
| 24 Nov | Top 5 first Rolex (carousel) 18128037973918862 | 102,500 | 68,544 | 502 | 391 | his face |
| 22 Dec | **Remake airport** (reel) 17919256743581193 | 76,380 | 60,898 | 294 | 442 | remake works: 75K in day 1 |
| 4 Dec | 4 checks (reel) 18028435838936727 | 52,570 | 44,570 | 1,153 | 491 | |
| 11 Dec | Long Game (reel) | 27,679 | 22,088 | 71 | 88 | |
| 7 Dec | Nicknames 9 (carousel) | 26,855 | 15,457 | 132 | 59 | |
| 30 Nov | Never buy at retail (carousel) | 18,253 | 12,142 | 81 | 69 | |
| 5 Dec | GMT 6 best (reel) | 13,004 | 11,057 | 69 | 73 | |
| 6 Dec | DJ41 green card | 12,863 | 8,800 | 22 | 37 | best card |
| 10 Dec | Tachymeter (reel) | 10,496 | 9,099 | 71 | 48 | |

**Weak:**
- History and knowledge reels without his face: 2–6K views (meteorite 3.8K, Royal Oak 3.7K, Oyster 2.1K, Deepsea 2.2K, CIA 3.3K, Buy borrow die 3.1K, Sky-Dweller bezel 5.7K, Saros 5.3K).
- Availability cards: 0.7–2.4K views.
- Website reels: about 1.2K.

**Lesson:** his face, rankings and "how it works" bezel reels win. Pure history reels without him are weak. That's why the Patek Japan and Pepsi 1954 reels now carry his face and voice.

## 3. Double down plan
- **Face remakes:** repost the top originals as remakes, ordered by the original's views. Same HeyGen voice and face, new hook, backgrounds, cover and visuals, 1.04x speed, zero new credits.
  - Order: pepsi_bezel (218K), top5_first_rolex (102K), datejust_top5 (101K), dont_just_make_money (45K), four_checks (31K), always_going_up (26K), ranking_availability (20K), never_buy_retail (17K, on hold), long_game (14K, todo), ranking_12_tier_list (14K, todo).
  - Airport remake: 76K views, posted 22 Dec.
- **Next round:** when a remake gets high views, remake it again with a new twist.
- **Knowledge:** make more "how this bezel or complication works" reels with his face in the corner, like the Pepsi bezel at 257K. The Pepsi 1954 reel follows that line.
- **Test and double down** (reels/tests/cta_hook_tests.md):
  - Each reel gets its own guide line, G1–G8, and a hook style, H1–H6.
  - Sunday 27 Dec: the weekly review scores keyword comments per 1K reach plus guide-page sessions.
  - The winner goes on 2–3 reels in week 2. The rest keep testing.

## 4. Grid plan and queue (reels/grid_queue.json)
- 3 columns: LEFT Face, MIDDLE Knowledge, RIGHT Availability.
- One set of 3 a day: Availability card 17:37, Knowledge reel 19:37, Face reel 21:37 Dubai.
- Each item: take the first `ready` one. Mark it `posted` with the media id and date.
- The card slot writes the day's picks to `today`. The reel slots post only if that day's card went out.
- Card price must match live Shopify, else skip that card and tell Tarek in one line.
- **Availability order:**
  - Queue: 01_daytona_panda (posted 22 Dec), 05_royaloak_jumbo, 13_daytona_green, 08_aquanaut_5168g, 02_aquanaut_5167a, 12_royaloak_chrono_green, 06_daydate_iceblue, 14_offshore_diver_khaki, 09_nautilus_5811, 04_offshore_26238st, 07_gmt_sprite, 03_nautilus_5711, 11_gmt_pepsi, 10_daydate_olive.
  - Price mismatches on 05 and 13: fixed 23 Dec. The live order is in reels/grid_queue.json.
- **Knowledge:** sky_dweller_saros (posted 22 Dec, 18107566319382514) → **patek_japan_part1** → **pepsi_1954** → rm27_04_strings → rootbeer_vs_seadweller → landdweller_vs_skydweller (post unchanged) → hairspring.
- **Face:**
  - remake_airport (posted 22 Dec, 17919256743581193).
  - Ready, in this order, with their guide lines: remake_top5_first_rolex (G7), remake_datejust_top5 (G4), remake_pepsi_bezel (G8), remake_four_checks (G2), remake_dont_just_make_money (G1), remake_ranking_availability (G3), remake_always_going_up (G6).
  - remake_never_buy_retail: needs_price_ok (old summer prices; Tarek must confirm).
  - Need a Face cover: daytona_rainbow_avatar, hidden_crown, datejust_box_papers.
- Stock: 6 Knowledge and 7 Face ready, so about 6 days of full sets. **Build more Knowledge reels next.**

## 5. Every video (reels/publish/)
Each finished reel has `<name>_reel_9x16.mp4`, `<name>_cover_9x16.jpg` and `<name>_caption.txt`.

**Waiting (not posted):**
| Name | Column | HeyGen / source | Price on it |
|---|---|---|---|
| pepsi_1954 | Knowledge | look F 16428a88…, video **3bc63f65111c38d65b0dcfd09d5ece29** (67 s) | GMT Pepsi 126710BLRO Jubilee AED 115,000 / $31,314 (product 7304919121991) |
| patek_japan_part1 | Knowledge | Lounge green 5accb4bd…, video **13bb0235ac326e3c6e6a6c4d6dc70582** (90 s) | Nautilus 5712/1A-001 AED 800,700 / $218,026 (product 7259887861831) |
| rm27_04_strings | Knowledge | his voice | none |
| rootbeer_vs_seadweller | Knowledge | his voice | AED 85,000 each |
| landdweller_vs_skydweller | Knowledge | his voice | post unchanged |
| hairspring | Knowledge | his voice | Explorer II 226570 AED 45,000 |
| remake_top5_first_rolex | Face | HeyGen 9b15202e7ba25fea4ba58787a65604d2 | per caption |
| remake_datejust_top5 | Face | HeyGen 2db4956bdfcf0732a3757a24c39bde80 | #1 spoken price cut, store 89,000 shown |
| remake_pepsi_bezel | Face | HeyGen cec4acecaf79e2af84a831637b672f91 | per caption |
| remake_four_checks | Face | HeyGen 3052d62d61ab5e4a74b79eb2443748d1 | |
| remake_dont_just_make_money | Face | relaxed-curie reels/drafts/final_trial1/video.mp4 | |
| remake_ranking_availability | Face | HeyGen 75f8793f64a6bac9e381b2be4eecfa29 | |
| remake_always_going_up | Face | HeyGen 025370239019b89902e76b3fee6c8f1e | |
| remake_never_buy_retail | Face (hold) | HeyGen ea9787a4b5ca854f9e6b45a510295d41 | needs Tarek's OK |
| daytona_rainbow_avatar | Face (no cover) | look G, HeyGen 7928f610fcc4e6d7b4bedd671c985745 | Price on request |
| hidden_crown | Face (no cover) | look A, HeyGen 0736a7457aca08bcf141e9c52a3f75e7 + ending c5e093da468c6da65e3afc65bdb9c763 | |
| datejust_box_papers | Face (no cover) | his own video | DJ41 126334 green AED 74,500 |
| Remakes still to build | | long_game (HeyGen 178b86043a015f6b6ded64239fea6191), ranking_12_tier_list (HeyGen 1618b1737884de1f50f7b93a79933e5b) | |
| Older, check before use | | gmt_126715chnr_below_retail v1–v3, skydweller_336239_below_retail, website_tour, gmt6_best_4x5, daytona_rainbow (no face), oyster_1927 v2, rolex_4_checks, the how-to-buy 4x5 videos | |

**Posted reels:**
- airport carousel 24 Nov (18156252226536822)
- top5 first Rolex 24 Nov (18128037973918862)
- website 24 Nov
- never buy retail carousel 30 Nov
- Datejust top 5, 3 Dec (18099720365147035)
- 4 checks, 4 Dec
- Day-Date how-to-buy 4 Dec
- GMT 6 best, 5 Dec
- website, 6 Dec
- nicknames, 7 Dec
- Sky-Dweller below retail, 7 Dec
- Root Beer below retail, 8 Dec
- Batman bezel, 8 Dec
- Pepsi bezel, 9 Dec
- tachymeter, 10 Dec
- Long Game, 11 Dec
- meteorite, 12 Dec
- Royal Oak 1972, 13 Dec
- Oyster 1927, 14 Dec
- Deepsea valve, 15 Dec
- CIA gold, 16 Dec
- Oyster swim, 17 Dec
- Sky-Dweller bezel, 18 Dec
- Buy borrow die, 19 Dec (17999782443055589)
- Saros, 22 Dec
- remake airport, 22 Dec

Cards were posted 6–22 Dec; the last one is the Panda, 22 Dec (18103510718659287). The 22 Dec set also went to TikTok, YouTube and Threads through Metricool.

**Local only (not in git, too big):** reels/patek_japan/avatar_raw.mp4 and reels/pepsi_1954/avatar_raw.mp4 (213–243 MB). Downloading them again from HeyGen is free with get_video on the video ids above. The extracted voice.m4a, words.json and starts.json are in git.

## 6. Routines (run in the new chat session_01VAmQ1Vt3R586jE4Au4i3WU; don't touch)
| ID | What | When (Dubai) |
|---|---|---|
| trig_01VY2ysgtX2f8RGaBAXGppTu | Grid set: card, Knowledge reel, Face reel + Metricool cross-post | 17:37 / 19:37 / 21:37 |
| trig_01GcHvM4MW9SN8r2VagL3ruZ | Video stories v3 (6 a day) + comments | 12:17 |
| trig_01PrK4GPndDTXAQjWGv7sqwg | Remake build (1 a day, no posting) | 05:52 |
| trig_01KKyLtiRVuaVSsUPyykt5NQ | Weekly review + double down | Sun 09:47 |
Paused, don't restore: trig_01HXmPYnxbE4JbFJXLAvKCQd, trig_01N5tXax61irXCVGgaqFv5tw, trig_01776SmksZYDY2KJWCoJfivu, trig_01Rd3VukwmDdEg1WXKQupcNV (chat 04), the chat 05 ones, and every older one in CLAUDE.md.

## 7. Video setup and build scripts
- **HeyGen avatar:** create_video_from_avatar.
  - Voice 1802f0d2ffc84b868c07e11288abca8b, speed 1.1, engine starfish, 9:16, 1080p. Default avatar engine.
  - Write numbers as words in the script ("nineteen fifty-four", "one hundred and fifteen thousand dirhams"); on-screen text keeps the digits.
  - Get his yes and say the cost first. About 30 credits for 67 s, about 34 for 90 s; max 50 per video.
  - Poll get_video; it takes about 5 min. Then download video_url.
- **Looks:** use only A, Lounge green, E (on hold), F, Lounge beige, G, never the same twice in a row. Log every use in reels/avatars/looks_used.txt.
  - Last two: Lounge green (22 Dec), **F (23 Dec)**.
  - **Next: Lounge beige a638485bd6a2c700b4047403ac969ee8**, then G d7636290709619391aea5c1d6d3ca71b, then A 7d666e0f6fd515b776637a8da01d1d53.
- **Knowledge reel with his face** (template: reels/pepsi_1954/ and reels/patek_japan/):
  1. Write `build.py` with LINES = (scene, sentence), scene drawings in `scene()` and Ken Burns brand backgrounds. Run `python3 build.py` for a silent preview timed from word counts, and send it first.
  2. After the HeyGen render:
     - `ffmpeg -i avatar_raw.mp4 -vn -c:a aac voice.m4a`
     - Make a 16 kHz wav.
     - faster_whisper small.en with word_timestamps writes `words.json`.
     - Map each LINE's first word to get `starts.json`.
  3. Cut-out: `STEP=3 BOX=0,380,1080,1920 python3 reels/patek_japan/cutout_fast.py avatar_raw.mp4 <dir>`. It uses rembg u2net_human_seg, a soft edge and a bottom fade; about 7 min for 67 s.
  4. Final:
     - Command: `VOICE=voice.m4a CUT=<dir> python3 build.py ../publish/<name>_reel_9x16.mp4` (about 35 min for 67 s).
     - Layout: his face is 500 px wide in the bottom-right corner; captions sit at y 1330 with a black stroke and follow the real word times.
     - There are no captions on the watch and guide end cards.
  5. Cover: `python3 cover.py`, in the Knowledge style (green Rolex boutique, Rolex circle top right, watch in the centre, white + mint headline).
  6. Self-check stills and the cover before sending.
  7. Commit and add the reel to grid_queue.json.
- **Face cover:** reels/face_cover/build.py (approved airport layout: 2 store watches big in the centre, him small bottom right, "FORMER ROLEX EMPLOYEE", white headline + yellow bar).
- **Remakes:** reels/remakes/ (engine.py, README.md recipe, per-reel scripts *_xx.py, queue.json with sources and views, cutout.py / cutout_mp.py).
- **Stories:** stories/video/build_v3.py, giving v3_day<K>_<n>.mp4 (approved). Cards come from stories/cards/build.py; data is in stories/cards/stories.json.
- **Other engines:** reels/long_game/build.py, reels/engine/ (Saros, RM27, etc.), reels/howtobuy_template/.
- **Backgrounds:** reels/backgrounds/{rolex,ap,patek}/ only. Use the brand's own, rotate them, keep them dark.
- **Watch PNGs:** stories/video/img/<product id>.png, or Shopify featuredMedia (avif → png with PIL).
- **Scripts bank:** reels/scripts/face_scripts_v1.md (10 avatar Face scripts, not rendered yet; each needs his OK and credits).

## 8. Posting tools
- **Windsor Instagram** (account 17841447657748130):
  - Actions: create_video_post {video_url, cover_url, caption, share_to_feed true}, create_image_post, create_story {video_url|image_url}, reply_to_comment, delete_comment.
  - On a 60 s timeout, send the IDENTICAL call again about 45 s later; Windsor de-dups for 10 min and returns the media id.
  - get_data covers 30 days. Fields: media_views, media_reach, media_saved, media_shares, follower_count, followers_count.
- **Metricool** blogId 8141175 (TikTok, YouTube, Threads): createScheduledPost about 10 min ahead, timezone Asia/Dubai. Details are in CLAUDE.md "Update 16 Dec".
- **Shopify:** prices in priceRangeV2. USD = AED / 3.6725.

## 9. Open items
- Build more Knowledge reels: the queue has about 6 days left.
- Face covers for daytona_rainbow_avatar, hidden_crown and datejust_box_papers.
- remake_never_buy_retail needs Tarek's price OK.
- Remakes still to build (routine does 1 a day): long_game, ranking_12_tier_list.
- Card price mismatches: none left (fixed 23 Dec, see section 10).
- Comments waiting for Tarek, no reply: @jake_invests (price complaint), @hanifloonat (negotiation), @rajnisharora711 (accusation), @aokbrooklyn (super clones).
- Remind Tarek to add the Dubai location tag to each post in the app.
- Look E: a clean training clip is still needed from Tarek.
- Older shop items:
  - Batch-4 "price on request" prices.
  - Day-Date 128238-0105 and -0128.
  - Duplicate White 126231 listing 7307788976199.
  - Patek 5990/1R-001, 15510ST duplicate, 5261R dial, 15720ST price swap.
- Private Shopify pages: awc-handoff-private, awc-reel-quality-rules-private, awc-knowledge-base-private, awc-reel-ideas-inbox-private, awc-reel-queue-private, awc-course-knowledge-private, awc-pricing-rules-private.

## 10. Update 23 Dec 2026 (handover finished, 17:30 Dubai)
- All 4 routines fire into session_01VAmQ1Vt3R586jE4Au4i3WU (IDs: last section of CLAUDE.md).
- Old chat 05 pushed its last work: pepsi_1954 (his voice + face, HeyGen 3bc63f65111c38d65b0dcfd09d5ece29), queued in Knowledge after patek_japan_part1. The "Patek render" was this video; patek_japan_part1 was already finished.
- Cards re-made at live store prices: 13_daytona_green AED 300,000, 05_royaloak_jumbo AED 368,650 (next after 08_aquanaut_5168g). 02_aquanaut_5167a was already right (AED 398,000).
- reels/cards/build.py: `python3 reels/cards/build.py <ID> ...` re-makes only those cards; captions keep the "📍 Dubai, UAE" line.
- Queue: reels/grid_queue.json. Waiting for Tarek: prices in remake_never_buy_retail (on hold) and remake_always_going_up.

## 11. Top 10 redo plan to mid-January (added 23 Dec, for chat 05)
- **Insights:** reels/remakes/INSIGHTS_23dec.md has the account numbers, new followers a day, the audience, every post of the last 30 days ranked by views (views, reach, likes, comments, saves, shares, media id), the all-time top 18, and what wins.
- **Top 10 to redo:** reels/remakes/queue.json → `redo_top10`, with rank, original views, column, existing remake, redo plan, suggested slot, price OK needed and status. Each reel has a file in reels/remakes/scripts/NN_<key>.md with the full original script, word for word, plus the redo rules.
  1. Never buy at retail, 573K: 30 Dec, after Tarek OKs prices
  2. Lose money when you walk out, 482K: 31 Dec
  3. Always going up, 477K: 3 Jan
  4. Lost their value, 464K: 1 Jan
  5. Make you money, 433K: 2 Jan
  6. Ranking availability, 398K: 4 Jan
  7. Pepsi bezel, 257K: Knowledge bezel series from 30 Dec
  8. 5 best Datejust, 147K: Knowledge "5 best" series from 31 Dec
  9. Airport, 122K: 5 Jan
  10. First Rolex, 108K: 6 Jan
- **Order:**
  - The 6 built Face remakes left run 24–29 Dec. Today's 23 Dec Face is remake_top5_first_rolex.
  - Then the redo round. From 7 to 15 Jan: the long_game and ranking_12_tier_list remakes, the face_scripts_v1 avatar scripts, and 2nd variants of each week's winners.
- **Every new HeyGen render:** tell Tarek the exact credit cost first and wait for his yes. About 410 credits are left, and they reset 10 Jan.
- **Prices:** every price in the old scripts is OLD and never reused. Store prices come from Shopify; boutique and market prices only from Tarek.
- **Routines:** not changed.

## 12. Full history (23 Dec, 18:00 Dubai)
- reels/FULL_HISTORY_05.md: Tarek's orders, plans, numbers, every reel and script, open items, day-by-day plan to 15 Jan.
- Queue changes: landdweller_vs_skydweller on hold (Land-Dweller 40 is now AED 85,000, so "same price" is wrong); datejust_box_papers moved to Knowledge, needs a price fix (store AED 70,000).
- reels/remakes/engine2.py is an untested first draft; half-finished remakes are in reels/remakes/wip_23dec/.
