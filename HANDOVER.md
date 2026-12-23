# HANDOVER – Advance Watch Co (21 Dec 2026)

The rules are in CLAUDE.md, in the section "STANDING RULES – Advance Watch Co". This file holds everything else.
Repo: tarektmz-tmz/covr-ads. Work branch: **claude/amazing-archimedes-nqhbup**.
Raw file base: https://raw.githubusercontent.com/tarektmz-tmz/covr-ads/claude/amazing-archimedes-nqhbup/
The old chat was session_01VAmQ1VeZJes244cGQDfrLo.

## 1. Brand
- **Advance Watch Co**: new Rolex, Patek Philippe and Audemars Piguet watches in Dubai.
- Website: advancewatchco.ae (Shopify advance-watch.myshopify.com).
- Instagram: @advance_watchco.
- Owner: Tarek, a former Rolex employee.
- Sale terms (9 Dec):
  - Viewing and collection in Dubai.
  - 25% deposit to hold a watch.
  - The watch is released only after the payment clears. No third-party pickups.
- Logos:
  - reels/remakes/assets/awc_white.png (white, transparent).
  - reels/howtobuy_template/assets/awc_black.png (black, transparent).
  - Round Rolex logo: reels/publish/awc-logo4-rolex.png.

## 2. Styles and templates
| Look | Where / how |
|---|---|
| **Availability card** (feed, RIGHT column) | Beige background, green "AVAILABLE" pill, Inter font, white boxes with 🇦🇪 AED and 🇺🇸 USD, then CONDITION / INCLUDED / WARRANTY boxes, then "DM to order · WhatsApp in bio". 1080x1350 feed cards: reels/cards/slide_<ID>.jpg, caption <ID>.txt (14 cards). Same look at 9:16 for stories: stories/cards/build.py (data stories/cards/stories.json, run `python3 stories/cards/build.py day<K>_<n>`). |
| **Knowledge cover** (MIDDLE column) | Green Rolex boutique background, white Rolex crown circle top right, store watch PNG in the centre, condensed white headline plus a mint green second line at the bottom. All current covers in reels/publish/*_cover_9x16.jpg use this look (builder: reels/engine/ref2/cover.py). |
| **Face cover** (LEFT column) | His face plus watches, bold white headline with a yellow highlight bar, "FORMER ROLEX EMPLOYEE" small on top. **No template exists yet.** Build one before the first Face post. |
| **Reel visuals** | Ken Burns boutique backgrounds, big serif caption word in the middle, Oswald info cards, glow behind store watch PNGs, his faded avatar cut-out in one corner. Engines: reels/remakes/engine.py (+ README.md recipe), reels/long_game/build.py, reels/engine/. |
| **Faded avatar** | rembg u2net_human_seg cut-out, 4px soft edge, bottom 16% fades out, about 640x620 px in a bottom corner at y 1790, logo in the opposite corner. Stays in one corner (2–3 moves max). Code: reels/long_game/cutout.py, reels/remakes/cutout.py / cutout_mp.py. |
| **Backgrounds** | reels/backgrounds/{rolex,ap,patek}/ (1080x1920, darkened). Only the brand's own boutique, rotated, never the same one twice in a row. |
| **Hot deal story** (red) | Dark background with red glow, rotated red "🔥 HOT DEAL · CATCH IT NOW" banner, "⏳ LIMITED OFFER" pill (with the old price struck through when there is one), red price box, 3 info boxes. Template: stories/offers/template/slide_*.html + shot.js (`node shot.js $PWD/slide_x.html out.jpg`, watch PNG from Shopify next to it). Finished stories are in stories/offers/. |
| **How-to-buy carousel** | reels/howtobuy_template/ (README has every step). |
| Colours | Hot deal red #E10600; gold labels #C9A45C; mint green headline; beige cards. |
| Fonts | Inter (cards), Oswald (reel cards), serif caption word, condensed bold (covers). |
| Safe zone | x 90–990, y 230–1700 on 1080x1920. |

## 3. HeyGen
- **Voice:** DJI Mini 1802f0d2ffc84b868c07e11288abca8b, speed 1.1.
- **Avatar looks**, in rotation order (log every use in reels/avatars/looks_used.txt):
  1. Pool & sofa A 7d666e0f6fd515b776637a8da01d1d53 (**last used 17 Dec**, hidden crown)
  2. Lounge green 5accb4bd2f7ccfc4ca0ccf99bc52a832 ← **next look**
  3. Grid wall beige E 215bf293c85dc8064793e86cc359f54a
  4. Lounge black t-shirt dcdaad3ca503a142452713849dfec71e
  5. Selfie 95af2eefceb34bee8989f7ffa642573e
  6. Grid wall selfie F 16428a88dae1274af46b7d8a3741f201
  7. Lounge beige a638485bd6a2c700b4047403ac969ee8
  8. Beach window selfie G d7636290709619391aea5c1d6d3ca71b
- Sheet of all looks: reels/avatars/avatar_looks_sheet.jpg. Avatar group: e85a5d6781b64b42b719d7a6600c373e (1 digital-twin slot left).
- Brand files in the HeyGen library: batch b1101eb14dd5459fb393df3479544177.
  - Logos: f211032f… (white), 7fbb21d5… (black).
  - Watch PNGs: 91bd27d0… (Panda), 62a3b42f… (126713GRNR), 1a3529b8… (Sprite), ae4c5fe2… (DJ41 green), c529a9f3… (AP 67651ST).
  - Covers: fff04263… (CIA), 03b23751… (Buy borrow die), f61c9bc9… (Long Game).
- Original renders of past reels are listed in reels/remakes/queue.json. Downloading them is free.

## 4. Finished files (all in reels/publish/ unless noted)
**Ready, NOT posted yet** (each has reel_9x16.mp4, cover_9x16.jpg and caption.txt):

| Name | Type → column | Note |
|---|---|---|
| sky_dweller_saros | Knowledge (his voice, no face) | "It knows November has 30 days". Sky-Dweller 336934 black Jubilee AED 93,000 (matches the store). Missed its 19 Dec slot. |
| rm27_04_strings | Knowledge | "Nadal's $1M watch hangs on strings". No price. |
| rootbeer_vs_seadweller | Knowledge | "Same price. Sky or sea?" AED 85,000 each. |
| landdweller_vs_skydweller | Knowledge | "Same price. New or complicated?" Owner said: post it unchanged. |
| hairspring | Knowledge | "Why is this Rolex spring blue?" Explorer II 226570, AED 45,000. |
| daytona_rainbow (+ _avatar_reel) | Face (avatar look G) | 126598RBOW, "Price on request". Cover needs the Face style. |
| datejust_box_papers | Face? (his own video) | DJ41 126334 green AED 74,500. Cover is in the Knowledge style. |
| hidden_crown_reel_9x16.mp4 | Face (avatar A) | No cover yet. |
| remake_airport, remake_pepsi_bezel, remake_top5_first_rolex, remake_datejust_top5, remake_dont_just_make_money, remake_four_checks, remake_always_going_up | Face (his avatar, corner cut-out) | 7 remakes built (queue reels/remakes/queue.json). Covers are in the Knowledge style and need Face covers. |
| gmt_126715chnr_below_retail_v3*, skydweller_336239_below_retail, website_tour, gmt6_best_4x5 | older | Check before use. |

**Stories:**
- Daily cards: stories/cards/day<1-7>_<1-6>.jpg.
- Hot deals: stories/offers/*.jpg. Posted 19 Dec:
  - Panda 132k (media 18125418484745044)
  - GMT 126713GRNR "selling at retail" (17996887502862078)
  - Sprite 65k (18118164599229799)
- **Product listings:** shop/new/ (cut-outs).
- **Older work:** branch claude/relaxed-curie-4cx06p (stories queue, shop/WATCH_LISTING_TEMPLATE.md, AVIF images a/).
- **Private Shopify pages:** awc-handoff-private, awc-reel-quality-rules-private, awc-knowledge-base-private, awc-reel-ideas-inbox-private, awc-reel-queue-private, awc-course-knowledge-private, awc-pricing-rules-private.

> **23 Dec: section 5 is out of date.** Current routines: last section of CLAUDE.md. Queue: reels/grid_queue.json.

## 5. Scheduled routines (all fire into the OLD chat session_01VAmQ1VeZJes244cGQDfrLo)
| ID | What | When | State 21 Dec |
|---|---|---|---|
| trig_01VYSQxyZXUc6FTiaDdzUebp | 6 Available stories (day K) + comment replies/spam delete | daily 12:17 Dubai | ON (stories are OK under the grid rule) |
| trig_01776SmksZYDY2KJWCoJfivu | Build 1 remake (no posting) | daily 05:52 Dubai | ON |
| trig_01GhkYb5jpQGEPi1CFdWA382 | Weekly Instagram review | Sunday 09:47 Dubai | ON |
| **trig_01PBgp5pyrqgdhEt1fQB4z2S** | **Grid set of 3: Availability → Knowledge → Face** (queue reels/grid_queue.json; shows Tarek the set, posts only after his OK; no single posts; Metricool cross-post) | daily 19:37 Dubai | **ON (new 21 Dec)** |
| trig_01YH25TDaNDr12P5Mewyvu1E | Single Availability card post | 13:25 + 17:25 Dubai | PAUSED 21 Dec (grid rule) |
| trig_01BEoj66s8dNSHgfu11hSvu9 | RM 27-04 reel (single) | 21 Dec 09:00 Dubai | PAUSED |
| trig_01Eyu12uDzq3utukMRL3ay8Y | Root Beer vs Sea-Dweller reel | 22 Dec | PAUSED (grid rule) |
| trig_01Vm4ZNRn6JDcv6JoNDA91WH | Land-Dweller vs Sky-Dweller reel | 23 Dec | PAUSED |
| trig_015cZnN3aPUgnEkErEVSH6ss | Datejust box & papers reel | 24 Dec | PAUSED |
| trig_01YTiG3ozc7nzqRCJnQRvSL2 | Daytona Rainbow avatar reel | 25 Dec | PAUSED |
| trig_01DcSxH6cwsgvVPaJcf1eJc1 | Hairspring reel | 26 Dec | PAUSED |
| trig_01Ryw4zXQTci6cX2VHpbzeaZ | Remake reels, 1 a day | 21–31 Dec 19:37 | PAUSED |

Other routines, not made by this chat: Bank application status trig_01CvTaZMb4uEbpzWx5sgcu1W, Morning brief trig_01XFpKdoeCtuQEXFFea2ierR, Heartbeat trig_01Vy8AV1NzLSgn6NbwXaemB5.

All feed posting now goes through the set-of-3 routine only. Paused single-post routines stay paused (their content is in reels/grid_queue.json). Stories stay free (daily routine).

## 6. Posting tools and accounts
- **Windsor** (Instagram, free plan, 1 account): connector `instagram`, account **17841447657748130**.
  - Actions: create_image_post, create_video_post (share_to_feed true, cover_url), create_story, reply_to_comment, delete_comment.
  - Never retry after a timeout: check get_action_history first.
  - get_data only reads the last 30 days.
- **Metricool** brand blogId **8141175**:
  - TikTok @advanc_watch_co
  - YouTube UC-vzP5NU1epLrQgtPHl5YLg
  - Threads @advance_watchco
  - The date must be in the future. Use timezone Asia/Dubai; responses show the time in Singapore time.
- **Shopify** (Admin GraphQL): prices are priceRangeV2. To set "price on request", change 3 things: the price, the `price-on-request` tag and the custom.hide_price metafield.
- **Meta:**
  - Portfolio 474037183330933, Page 1451481391389082, ad account 1984129571680857.
  - The draft ad is OFF. NO ads without his go.
- Teachable course: https://luxurywatchesguide.teachable.com/p/the-ai-content-machine-1099226

## 7. Posted and what's next
**Feed, 8–19 Dec:**
- **Reels, one a day at 09:00 Dubai:** Batman bezel 8 Dec, Pepsi bezel 9, tachymeter 10, Long Game 11, meteorite 12, Royal Oak 1972 13, Oyster 1927 14, Deepsea valve 15, CIA gold 16, Oyster swim 17, Sky-Dweller bezel 18, Buy borrow die 19 Dec (17999782443055589).
- **Cards, two a day:**
  - 14 Dec: Panda, RO Jumbo
  - 15 Dec: Aquanaut 5167A, RO Chrono green
  - 16 Dec: DD ice blue, Offshore Diver
  - 17 Dec: Nautilus 5811, Offshore 26238
  - 18 Dec: Sprite, Nautilus 5711
  - 19 Dec: Pepsi (18103615238400544), DD olive (18138117925886612 = **newest post, top left**)
- **20 Dec:** nothing posted (the chat was idle). The 20 Dec stories, cards, Saros reel, weekly review and remake build were all missed.

**Next 3 posts in grid order (not posted, waiting for his OK):**
1. **Availability:** card 01_daytona_panda (AED 140,000, matches the store). The AED 132,000 Panda story was a one-off special price; the card stays at AED 140,000.
2. **Knowledge:** sky_dweller_saros reel (AED 93,000, matches the store).
3. **Face:** remake_airport (his avatar). **It needs a new Face-style cover first** (his face + watches, yellow highlight bar, "FORMER ROLEX EMPLOYEE").

## 8. Unfinished
- Build the Face cover template, then remake the covers of the Face reels (7 remakes, Rainbow, hidden crown, Datejust box & papers).
- Grid routine waits until the Face reel has a Face-style cover: nothing gets posted until then (Face cover style to confirm with Tarek).
- Cards with outdated prices (re-render before use):
  - 05_royaloak_jumbo: card 360,000, store 368,650.
  - 13_daytona_green: card 309,000, store 300,000.
  - Check the other cards before each set.
- Remakes left to build: ranking_availability, never_buy_retail, long_game, ranking_12_tier_list (the daily build routine does one a day). Tell him when all are ready.
- Missed weekly review (20 Dec): it runs again on Sunday 27 Dec.
- 3 comments waiting for his decision since 18 Dec, with no reply: @hanifloonat (negotiation), @rajnisharora711 (accusation), @aokbrooklyn (super clones).
- Rolex Buying Guide:
  - Draft pages are hidden, with noindex.
  - The sales page is in theme 162411380807, sections/rolex-guide-sales.liquid. That theme is not published.
  - Artifact: https://claude.ai/artifact/WZd1Ym2UfQx9NGqvEumWAV
  - Sales and welcome pages went LIVE on 19 Dec. Paywall = Whop. Nothing open here.
- From before:
  - Prices for the batch-4 "price on request" watches.
  - Day-Date 128238-0105/-0128.
  - Duplicate White 126231 listing 7307788976199 (AED 73,000).
  - Patek 5990/1R-001, 15510ST duplicate, 5261R dial, 15720ST price swap.
- Local only, not in git: stories/auto/replied_comments.txt (comment ids already answered) and posted_<date>.txt.


## 9. Update 23 Dec 2026 (handover finished, 17:30 Dubai)
- All 4 routines fire into session_01VAmQ1Vt3R586jE4Au4i3WU (IDs: last section of CLAUDE.md).
- Old chat 05 pushed its last work: pepsi_1954 (his voice + face, HeyGen 3bc63f65111c38d65b0dcfd09d5ece29), queued in Knowledge after patek_japan_part1. The "Patek render" was this video; patek_japan_part1 was already finished.
- Cards re-made at live store prices: 13_daytona_green AED 300,000, 05_royaloak_jumbo AED 368,650 (next after 08_aquanaut_5168g). 02_aquanaut_5167a was already right (AED 398,000).
- reels/cards/build.py: `python3 reels/cards/build.py <ID> ...` re-makes only those cards; captions keep the "📍 Dubai, UAE" line.
- Queue: reels/grid_queue.json. Waiting for Tarek: prices in remake_never_buy_retail (on hold) and remake_always_going_up.
