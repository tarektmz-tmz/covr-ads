# COVR Ads – Claude notes

COVR = padel racket covers (Bali). Site: padelcovr.com. Shopify store: `znv4f0-th.myshopify.com`.

## My rules
- Keep answers short. Be very specific with click-by-click steps.
- Group reports: plain words, copy-paste ready, use "I" not "we". Format:
  `Ads update day N` → visitors from Bali, by source → most visited pages → spent / clicks / add to cart / sales.
- Keep my original ad designs. No dark panels, no new headlines unless I ask.
- Don't save, commit or push anything until I say so.
- Confirm the plan before spending credits. Don't waste Adspirer credits (failed calls count too).
- Use free Shopify analytics (ShopifyQL) for reports when possible.

## Key IDs & settings
- Meta ad account: `969524312328512`
- Campaign: `120249949986890296` (Traffic → website, Bali only, ends Oct 28)
- Ad set A (Latte + other ads): `120249949987040296` – Instagram only, optimizes Landing Page Views
- Ad set B (Vanilla Cream / padel girls): `120249950036820296` – best performer
- Budget: ~Rp100K/day total (started Rp200K). Prepaid balance + 11% VAT on ad spend.
- Ad images hosted on Shopify Files: `covr-ad1-grip-breathe.jpg`, `covr-ad2-did-you-know.jpg`, `covr-ad3-unboxing.jpg`, `covr-ad4-padel-girls.jpg` (1080x1350).
- Margin: cost ~Rp1.2M, price ~Rp3M ($249), shipping $10–20. Break-even ~Rp750K per sale (with 20% off). Target ≤ Rp450–500K per sale.

## Done
- Adspirer connected to Meta (needs a Facebook profile with Page Full control + ad account access).
- Campaign live with 4 ads, all traffic to website. Ad1 turned off. Facebook placements removed from ad set A.
- Results Oct 14–18: ~89K reach, 1,735 link clicks, Rp555,688 spent, 1 add to cart, 0 sales.
- Vanilla Cream: ~Rp603 per visit vs ~Rp1,019 for ad set A.

## Pending
- Check if Bali visitors see prices in USD or Rupiah (likely conversion blocker).
- Suggested: Rp60K/day Vanilla, Rp40K/day A. Confirm ad set B is Instagram only.
- Decision rule: ~4 days at Rp100K/day → keep going if ≥3 add to carts or 1 sale, else stop and fix the website.
- Add funds about weekly.
- Idea not started: COVR AI system (/ad-report, /new-ad-idea, /ad-learning).

## Gotchas
- Adspirer free plan = 15 actions/month (used up; resets Nov 11). Plus plan $49/mo if continuing. `get_tool_schema` / `search_tools` are free.
- Meta: campaign, ad set AND ad must all be ON. New ad sets come in PAUSED.
- Advantage+ audience: age max must be 65.
- "Missing Page permission" → give the Facebook profile Full control of the COVR Page, then reconnect Adspirer.
- Portfolio invite errors → open the invite in an Incognito window (browser was logged in as the wrong account).
- Shopify connector can point at another store → always check shopDomain is `znv4f0-th.myshopify.com`, use switch-shop if not.
- Meta "link clicks" ≫ Shopify visitors is normal-ish; compare with landing page views + Shopify sessions by landing page.

## Website work (Nov 2026)
Rules:
- Only real facts and real colours. Don't alter the product in AI images.
- AI photos: COVR shoot style (half body, hands or legs), one image per prompt, with real shoot photos as reference. Keep the strap off the cover front.
- Anything I must paste goes in a code block.
- I publish themes myself. Never edit the live theme: duplicate it (themeDuplicate) and edit the copy.

Store state:
- **Signature:** $249, collection `padel-racket-covers`, retitled "Signature".
- **Essential:** collection `essential`, 40% launch price, template suffix `essential`, no free pouch.
  - Colours: Vanilla Cream, Sky Denim, Ash.
  - Product IDs: Vanilla 15491458465882, Ash 15491458334810, Sky Denim 15491458433114.
- **Shipping:**
  - Essential profile 104618721370: free in Indonesia, $50 international.
  - General profile: free "International 20-30 days" plus DHL $19.99.
- **Pop-ups** (`covr-offer-popup`, `show_on` setting):
  - Signature: $50 scratch card, code **COVR50**, $249 minimum. /pages/offer shows the code on screen after sign-up, so no email is needed.
  - Essential pages: "40% off, no code".
- **Menu** `main-menu-collections`: Signature and Essential, shown as photo cards.
- **Source copies:** `store/theme/`, `store/essential-pdp/`, `store/popup-v2/`. AI photos are in `store/essential/ai/` (branch `claude/shopify-padelcovr-ad-images-zpmwq7`).

Pending:
- Publish the theme "COVR code on offer page 2026-11-08". It holds all the changes above.
- Optional: send COVR50 to the 28 earlier pop-up sign-ups (tag `popup-offer-20`). The automation draft is off.

Gotchas:
- Shopify API 2026-10:
  - Use fileDelete, not productDeleteMedia.
  - collectionUpdate takes `collection:`.
  - Discounts take `context:{all:ALL}`.
  - Use discountNode.
  - fileUpdate with originalSource replaces an image and keeps its ID.
- themeFilesUpsert: send the body as TEXT (the URL type silently does nothing). It is refused on the MAIN theme.
- Liquid: no filters inside `[]` lookups. Assign the value to a variable first.
- Canva media and export URLs are blocked locally. Export the design and let Shopify fetch the export URL.
- Shopify MCP says "sign in again": reconnect it in claude.ai Connectors (with COVR selected in Shopify admin), then start a new chat.


---
# Advance Watch Co (Tarek, Dubai watches) - SEPARATE PROJECT. Everything below applies only to this section.

New Rolex and luxury watches. Shopify advancewatchco.ae. Instagram @advance_watchco (Windsor account 17841447657748130). Most work files live on branch `claude/relaxed-curie-4cx06p` (stories queue, reel covers, shop/WATCH_LISTING_TEMPLATE.md, reels/MUST_DO_*.md). Private memory also in unpublished Shopify pages: awc-handoff-private, awc-reel-quality-rules-private.

## His rules
- Minimum words. Copy his examples and wording EXACTLY, add nothing of your own, grammar fixes only (say so). Soften guarantees ("100% viral").
- Plain words before any permission box. Warn before spending HeyGen credits or starting big builds. Verify a file exists and delivery is confirmed before saying "sent".
- Instagram crop: stay inside the safe zone (x 90-990, y 230-1700 on 1080x1920); the grid shows the centre 3:4 band. Overlay-check before sending.
- Every video gets a swipe-style POST COVER: 4:5 (1080x1350), boutique background, round Rolex logo top right, small logo above the title, his hook title, nothing else; posted as a carousel (cover, then video).
- Blur serial numbers; no phone numbers on images; never invent specs or prices; other dealers' posts are references only (own script, visuals, store prices).

## IDs and settings
- HeyGen: Tarek Selfie look 95af2eefceb34bee8989f7ffa642573e, beige look a638485bd6a2c700b4047403ac969ee8; voice 1802f0d2ffc84b868c07e11288abca8b, speed 1.1, starfish, 9:16 1080p. No artificial pauses; music via reels/tools/mix_music.sh VOL 0.05.
- Teachable course "The AI Content Machine", USD 199: https://luxurywatchesguide.teachable.com/p/the-ai-content-machine-1099226
- New watch listing: category TaxonomyCategory/aa-6-11 BEFORE shopify.* metafields; 16 metafields; image 1920x1920 transparent square (watch ~97% height); publish to Online Store 117694201927, POS 117694234695, Google 213112913991.

## Done
Authentication reel v8 posted; stories 19 and 21 Nov plus 7 custom watch stories posted; Teachable course live with licence; Oyster Perpetual 41 134300 Celebration listed (AED 75,000); swipe cover for the Top 5 first Rolex reel made.

## Pending
- Not posted: selfie reel v4, course reel v6, launch and explainer stories, Top 5 reel carousel.
- Daily 12:17 Dubai stories routine must be created from the chat that holds the Instagram tools. Info-story days paused until he picks a series.
- Reference reel sent on 25 Nov: recreate in our own style, skip watches we do not have (not started). Metricool timezone untested. Scripts C1-C5 await approval.

## Gotchas
- A routine that starts its own session has no Instagram/Shopify tools.
- Shopify: use featuredMedia, productUpdate(media:), fileDelete; set category before standard metafields.
- Git-excluded folders (course/, reels/private_drafts/, stories/auto/) vanish in a new session; HeyGen keeps renders.

## Update 25 Nov 2026 (site speed + theme)
- More rules: very short answers; don't ask him questions, decide and do; NO HeyGen credits without explicit approval; no routine automation messages; publish theme changes; comment replies natural (don't agree, disagree, argue or apologize).
- LIVE theme 162148483143 "Advance Watch – Filters + reviews loop Nov 24": its agent workspace has stale commits that can't publish. Don't edit it.
- NEW theme 162195505223 "AWC main (AVIF)": all latest work, NOT yet published. Tarek must publish it manually (Online Store → Themes → Publish); agent publish is refused. Edit this one from now on.
  - Has: theme images webp→avif; product-page founder photo like home page (square, "10,000+ Clients served at Rolex" badge covers his watch): sections/awc-why-trust.liquid + assets/awc-product.css (selectors prefixed `.awc-wt__grid`, awc-home.css loads later).
- All 751 products use AVIF media only (old webp kept in Files). AVIFs hosted in repo `a/` on branch claude/relaxed-curie-4cx06p, added via productUpdate with raw GitHub URLs. Reason: Shopify CDN serves alpha .webp to Safari as heavy PNG.
- Speed (phone, before → now): Home 193.8MB → 1.9MB, load 3.7s → 1.3–2.2s; Product 214.1MB → 2.1MB, 2.5s → 1.5s; Day-Date collection 8.8MB → 2.3MB. Re-test after the AVIF theme is published.
- Theme tools: theme_bash / theme_commit (themeId, script, description) / theme_publish (userConfirmed:true). Windsor Instagram: execute_action reply_to_comment, create_story.
- Pending: Tarek publishes "AWC main (AVIF)" then re-test speed; Patek import when Excel arrives (Twenty~4, Aquanaut, Nautilus, Cubitus, Golden Ellipse); faceless reels when footage arrives; optional 8th handover slot; optional delete zz-fmt-test files.

## Update 25 Nov 2026 (reels, stories, AI course chat)
New rules:
- CLAUDE.md is edited by several sessions: fetch main first, only append under the right project, never rewrite. Push to main only when he asks.
- Reference reels/posts from other dealers: rebuild the concept in our own script, visuals and store prices; never reuse their footage, photos, voice or prices.
IDs/settings:
- Routines: daily stories trig_01RX2AhMuMSoyaC7y6vYUmCn (DISABLED, holds the full instructions), weekly Instagram review trig_01B6eUCCLkVLSSPTxTzwvNKs. New listing product 9191440678983 (Oyster Perpetual 41 134300 Celebration). Private Shopify pages: awc-handoff-private, awc-reel-quality-rules-private.
- Posting media must be public raw GitHub URLs on branch claude/relaxed-curie-4cx06p (reels/publish/, stories/new-style-v4/). Carousel = create_carousel_post (cover image, then video).
Done:
- Selfie reel v4 (HeyGen da79f9a884eb55d86afba5c5490ebdd6) built and sent to him; course reel v6, launch story and explainer story built (all files private, not posted). Handoff written to the private Shopify page and CLAUDE.md.
Pending:
- Post (when he says): selfie reel v4, course reel v6, launch/explainer stories, Top 5 first Rolex carousel (4:5 video on blurred background). Restore the daily 12:17 Dubai stories routine from the chat that holds the tools. Choose info-story series. Build the reference reel he sent 25 Nov (skip watches we do not list).
Gotchas:
- create_trigger cannot pass connectors here: a routine in its own session cannot post. Create routines from the working chat.
- Git-excluded folders (course/, reels/private_drafts/, stories/auto/) and all rendered videos exist only in the old session workspace; he must save his copies, HeyGen keeps its renders.

## Correction 25 Nov 2026 (verified with list_triggers)
- The daily stories routine is ACTIVE: trig_01UaPp8uczLDTX24dcuhscpJ "Daily Available Now stories (12:17 Dubai)" (stories + comment replies + spam hiding). It fires into session session_01VAmQ1XCXh4HXtem7Mfamz5. If that chat is deleted, re-point it (update_trigger can't change the session: create a new one from the new working chat with the same prompt, then disable the old one). trig_01RX2AhMuMSoyaC7y6vYUmCn is the OLD disabled one; don't restore it.
- Month-end refresh trig_01UWbzMJLCxVA36ePE7dESQW (14 Dec) says to update trig_01RX2…: update trig_01UaPp… (or its replacement) instead.

## Update 25 Nov 2026 (stories routine moved)
- Daily stories routine is now trig_01GgghkNeUrMvtjRF6oWT1h1 "Daily Available Now stories (12:17 Dubai)", same prompt, fires into session session_01VAmQ1YekJpxMzTrdS8TCei. Old trig_01UaPp8uczLDTX24dcuhscpJ is DISABLED; trig_01RX2… stays disabled. Month-end refresh trig_01UWbzMJLCxVA36ePE7dESQW: update trig_01GgghkN… instead.
- stories/auto/replied_comments.txt did not carry over to the new session (git-excluded); the routine also skips comments already answered by @advance_watchco.

## Update 4 Dec 2026 (how-to-buy carousel template)
- Template saved: `reels/howtobuy_template/` (README has every step) on branch claude/amazing-archimedes-nqhbup. Carousel = slide 1 product card + 4:5 "5 steps to buy your <Model>" video with animated opening A.
- Title voice says only the model ("5 steps to buy your GMT"), nothing else. Max 1 HeyGen credit per watch (title + click line + step-3 line in one call), only with his OK.
- Posted: Day-Date 228235 carousel v2 (media 17921960349547927). Version with opening A ready (example/), not posted yet.

## Update 6 Dec 2026 (comments rule)
- Spam comments and comments promoting another dealer/seller/business: DELETE them (Windsor delete_comment), no reply, no need to ask. Replaces the old "hide" rule. Real people's questions or opinions are never deleted.

## Update 7 Dec 2026 (watch choice + history reels)
- Always pick the Jubilee bracelet version of a watch when the store has one (e.g. GMT Pepsi Jubilee, "Batgirl" 126710BLNR Jubilee AED 75,000).
- History reels (own line drawings from store photos, his voice, 1 HeyGen credit each): Oyster 1927 (OP 41 blue AED 45,000) and Royal Oak 1972 (15510ST blue AED 225,000) made; Deepsea gas valve and Pepsi vs Batgirl next. Deepsea D-Blue is not listed in the store: need its price.
- Everything (stories, comments, reels, weekly review, month-end refresh) runs from ONE chat; the other chats are stopped.

## Update 7 Dec 2026 (reel backgrounds)
- Reel backgrounds are in `reels/backgrounds/{ap,patek,rolex}/` (1080x1920, made by `reels/backgrounds/make.py` from his boutique photos). AP reels use only the AP backgrounds, Patek reels only the Patek ones. NEVER a Rolex store behind AP or Patek. For Rolex reels, rotate the 6 Rolex backgrounds so two reels in a row never share one (the old `ref2/bg.jpg` is overused).
- Carousels and cards use our Inter font (AVAILABLE card style), not copies of other accounts' fonts.
- (7 Dec) Every new video, his own included: pick a background that matches the video's brand and mood, switch it each time, and keep it darker so the watch/video stands out. Already-made reels stay as they are.

## Update 7 Dec 2026 (daily stories + non-stop cards)
- Stories EVERY day, 6 a day at 12:17 Dubai (trig_01VYSQxyZXUc6FTiaDdzUebp), product-card style, 1 watch each. Files `stories/cards/day<K>_<n>.jpg` (K = days since 2026-12-08 mod 7 + 1), data `stories/cards/stories.json`, build `stories/cards/build.py` (branch claude/amazing-archimedes-nqhbup). Each day: 2 high-demand Rolex, 1 ladies, 1 everyday Rolex, 1 Patek, 1 AP. Price-checked against Shopify before posting.
- Product cards non-stop from 14 Dec: trig_01YH25TDaNDr12P5Mewyvu1E, 13:25 + 17:25 Dubai, rotates the 14 cards in reels/cards/.

## Update 7 Dec 2026 (batch 4 listings + price fixes)
- Setting a price on a "Price on request" product needs 3 changes: variant price, remove tag `price-on-request`, AND metafield custom.hide_price = false.
- Batch 4 listed as Price on request (no prices given yet): Daytona 126598RBOW 9247583469639, Nautilus 7118/1200A-011 9247583961159, 7010/1R-013 9247584190535, 7010R-013 9247584321607, Complications 4947R-001 9247584583751, Calatrava 4997/200G-001 9247584813127, AP 67630BA 9247585009735, AP 67630BC 9247585140807. Images in shop/new/ (rembg isnet-general-use cut-outs). Day-Date 128238-0105 / -0128 were missing from the Excel.
- Datejust 36 126231 White (9194517725255) and Slate (9194517692487) Jubilee set to AED 74,000. Older duplicate White 126231 listing 7307788976199 still at AED 73,000.
- Blocked hosts (patek-res, AP, imgix) can be fetched via Shopify fileCreate, then downloaded from cdn.shopify.com; delete the temp files after.

## Update 8 Dec 2026 (move to a new chat)
- Tarek starts a NEW chat for daily work and the new business (personal brand + AI business course/digital product). The OLD chat session_01VAmQ1VeZJes244cGQDfrLo stays open: ALL scheduled tasks fire into it (stories, cards, reels to 18 Dec, weekly review, voice reminder 10 Dec, month-end refresh). Never duplicate them from the new chat.
- Full handoff: handoff/NEW_CHAT_8DEC2026.md on branch claude/amazing-archimedes-nqhbup.
- Explainer reels rule (8 Dec): HIGH-END only. Animate the real store photo of the watch (date, month window, bezel, crown move inside the watch); follow the reference's explanation beat by beat in our own wording, style and prices. No simple/fake drawings.

## Update 8 Dec 2026 (Dubai location)
- Owner wants the Dubai location on EVERY post, reel and story (to stop reach drifting to India). Windsor's Instagram actions have no location field, so: put "📍 Dubai, UAE" in every caption (card captions in reels/cards/*.txt already have it), and remind him to add the "Dubai, United Arab Emirates" location tag by editing the post in the app after it goes out. Stories can't get a location via API.
- Scheduled reel tasks with the caption written inside the task prompt: when posting, replace the line "Available now in Dubai." (or "Available now in Dubai, no waiting list.") with "📍 Dubai, UAE · Available now." (owner rule 8 Dec; this one change overrides "caption unchanged"). Caption files in reels/publish/ and reels/cards/ are already updated.

## Update 9 Dec 2026 (Meta business setup, no ads for now)
- Portfolio "Advance Watch Co" (474037183330933, email info@advancewatchco.com) holds: Page "Advance Watch Co" 1451481391389082 (linked to @advance_watchco), Instagram @advance_watchco, ad account "AWC Ads" 1984129571680857 (AED, Pacific time, prepaid ~AED 162, Visa 0210).
- Instagram auto-reply ON (Business Suite → Inbox → Automations): "Are you based in the UAE? ... viewed and collected in person at our Dubai location. Payment is completed before the watch is released."
- Draft ad "UAE – Root Beer below retail – DM" (Dubai + Abu Dhabi, 30–60, IG only, AED 100/day) is saved but OFF. Owner said 9 Dec: NO ads for now. Never publish without his explicit go.
- Old chronoshield.ae portfolio: balance paid, campaigns off, can't be deleted (system user + pixels). "Bali | vacation | life" portfolio scheduled for deletion.
- Windsor free plan = 1 account (Instagram). Don't remove it; Facebook Ads not connected.
- Strategy (9 Dec): sales focus on UAE-based buyers (filter by location, not nationality); fixed sale rules: viewing/collection in Dubai, no holds without deposit, release only after cleared payment, no third-party pickups.
- (9 Dec) Auto-reply text replaced with his own version (website link for prices, WhatsApp to confirm order, 25% deposit, same-day Dubai delivery, no third-party release).

## Update 9 Dec 2026 ("post" = story)
- When Tarek says "post this" about a watch photo/offer, he means a STORY (create_story, 9:16 card from stories/cards/build.py style), never a feed post. Offer story cards: stories/offers/. Windsor can't delete media (no instagram_manage_contents): wrong feed posts must be deleted by him in the app.

## Update 11 Dec 2026 (NO music)
- NO music in any video, ever (reels, stories, carousels, avatar videos). Voice only. Do not run reels/tools/mix_music.sh; this replaces "music via mix_music.sh VOL 0.05".
- The 12 queued reels (12–23 Dec) in reels/publish/ were re-made with voice only (same video, music removed). Long Game (posted 11 Dec) went out with music before the rule.
- (11 Dec) Avatar-beside-visuals style (Long Game) is approved: soft faded cut-out of him (no box, arms/hands visible), backgrounds switching. Rule: he changes sides (left/right) 4–5 times MAX per video, not every scene. reels/long_game/build.py enforces it (MAX_SIDE_SWITCHES=4); cut-out: reels/long_game/cutout.py.

## Update 12 Dec 2026 (remakes, 2 reels a day)
- Avatar faded style: he stays in ONE corner (best), or moves 2-3 times MAX in the whole video. reels/long_game/build.py default MAX_SIDE_SWITCHES=0.
- Remakes (owner 12 Dec, ZERO HeyGen credits: same script, voice and view of him, only new hooks/backgrounds/visuals; posting starts only when ALL 11 are built; posting task trig_01Ryw4zXQTci6cX2VHpbzeaZ is OFF until then, build task trig_01776SmksZYDY2KJWCoJfivu 05:52 Dubai) =  = top reels redone with a twist (new backgrounds, new cover, new scenes, 1.04x speed, new first caption line) using his original HeyGen renders (free download, NO credits). One remake built per day.
- Engine + recipe: reels/remakes/ (engine.py, cutout.py, README.md, queue.json = order + HeyGen IDs). Output: reels/publish/remake_<name>_*.
- He will send new videos: schedule them too (his footage, no music).
- (12 Dec, later) 3 HeyGen avatar renders were made for the Pepsi bezel, Datejust top 5 and 4 checks remakes, all with the same beige look. He did NOT want them made early or with the same look; keep them as they are, never repeat this. Use NO more HeyGen credits without his explicit OK. Remake posting: 1 a day 21-31 Dec at 19:37 Dubai (owner: posts 8-10 am or 7-8 pm) (trig_01Ryw4zXQTci6cX2VHpbzeaZ), queue order. Remakes are fixed once built (don't change them). His new videos go on the normal schedule. Later: re-make again whatever gets high views.
- (12 Dec) AVATAR MIX RULE: every new avatar reel uses a DIFFERENT look from the last one (never the same look twice in a row). Rotation (video looks): Pool & sofa A 7d666e0f6fd515b776637a8da01d1d53 → Lounge green 5accb4bd2f7ccfc4ca0ccf99bc52a832 → Grid wall beige E 215bf293c85dc8064793e86cc359f54a → Lounge black t-shirt dcdaad3ca503a142452713849dfec71e → Selfie 95af2eefceb34bee8989f7ffa642573e → Grid wall selfie F 16428a88dae1274af46b7d8a3741f201 → Lounge beige a638485bd6a2c700b4047403ac969ee8 → Beach window selfie G d7636290709619391aea5c1d6d3ca71b. Log the look used in reels/avatars/looks_used.txt. Sheet of all looks: reels/avatars/avatar_looks_sheet.jpg. Not yet uploaded as avatars: B orange shelves, C glass window, D grid wall black shirt (reels/avatars/avatar_backgrounds_7.jpg); don't upload without his OK (uses the digital-twin allowance, 3 of 5 left).
- (12 Dec) Owner asked to remove duplicate and setup looks. Deleted: Lounge beige (short), Lounge black (short), Lounge green (short), Natural Motion, Tarek Shammout 1, Podcaster photo. Kept the photo avatar 93cc9a81... (its id is the whole avatar group's id: deleting it could remove the group). Lounge green (short) also deleted.
- (12 Dec) F and G uploaded as avatars with his OK (group e85a5d6781b64b42b719d7a6600c373e, 1 credit each; 1 digital-twin slot left).

## Update 16 Dec 2026 (post on all channels)
- Owner rule 16 Dec: everything that goes to Instagram also goes to his other channels in Metricool (brand blogId 8141175: TikTok @advanc_watch_co, YouTube UC-vzP5NU1epLrQgtPHl5YLg, Threads @advance_watchco). Instagram itself still posts via Windsor as before.
- REELS: right after the Instagram reel succeeds, Metricool createScheduledPost for now + ~10 min (publicationDate timezone Asia/Dubai):
  - Post 1: providers tiktok + youtube, media = the reel raw URL, videoThumbnailUrl = the cover raw URL, text = the full IG caption. tiktokData.title and youtubeData.title = the caption's first line (TikTok title is REQUIRED). youtubeData type "short", privacy public, madeForKids false. tiktokData commercialContentOwnBrand true, autoAddMusic false (NO music rule).
  - Post 2: provider threads, text = the IG caption cut to under 500 characters using only its own lines (hook, the price block, "📍 Dubai, UAE · Available now.", the DM line). No new words.
- CARDS (image posts): the same image + caption to threads and tiktok (photo post, tiktokData.title = the caption's first line). YouTube can't take images.
- Stories stay Instagram only.
- First done: CIA gold Rolex reel 16 Dec (Metricool posts 470793426 TikTok/YouTube, 470792703 Threads).

## Update 17 Dec 2026 (reel ending rule)
- Every reel about ONE watch ends with him SAYING it is available, in the script itself (not only on screen): "<Model>, <price> dirhams. Available now in Dubai." (as in Long Game). Never end on the reference's last line. Check this before any HeyGen render.

## STANDING RULES – Advance Watch Co (handover 21 Dec 2026; these win over older lines above)
Full details: HANDOVER.md (repo root, branch claude/amazing-archimedes-nqhbup).
- Answers: very short, plain words. Don't ask Tarek questions: decide and do. Things he must paste go in a code block.
- GRID RULE (20 Dec): 3 fixed columns.
  - LEFT = FACE reels (him talking, value/rankings). Cover: his face + watches, bold white headline with a yellow highlight bar, "FORMER ROLEX EMPLOYEE" small on top.
  - MIDDLE = KNOWLEDGE reels (no face: models, complications, bezels, history). Cover: green Rolex boutique background, Rolex crown circle top right, watch in the centre, white + mint green headline at the bottom.
  - RIGHT = AVAILABILITY (beige "Available" cards with AED/USD price boxes).
- POSTING ORDER: always sets of 3: Availability, then Knowledge, then Face. If one isn't ready, wait and post the set together. No single extra posts. Stories anytime.
- Before posting a set, show Tarek the 3 posts and get his OK.
- PRICES: no price on any post unless Tarek confirms it. Always check it against Shopify first. USD = AED / 3.6725.
- CAPTIONS:
  - Line 1 is the hook.
  - Then the watch line: "<Model> · <Ref> · <material> · <dial>".
  - Then "🇦🇪 AED x | 🇺🇸 $y".
  - Then "📍 Dubai, UAE · Available now."
  - Then "📲 DM me or WhatsApp (link in bio)".
  - Hashtags: #rolex #<collection> #<ref> … #rolexdubai #dubaiwatches #luxurywatches #advancewatchco. Cards end with #dubaiwatches #advancewatchco.
  - Remind Tarek to add the "Dubai, United Arab Emirates" location tag in the app.
- CTA: "DM me or WhatsApp (link in bio)". Hot deal stories say "DM to order".
- HEYGEN: max 50 credits per video. Tell him the cost and get his yes BEFORE any credit is spent. Voice = DJI Mini voice ONLY (1802f0d2ffc84b868c07e11288abca8b, speed 1.1). No artificial pauses. NO music in any video.
- AVATAR LOOKS: a different look every time, never the same twice in a row, logged in reels/avatars/looks_used.txt. Rotation: Pool & sofa A → Lounge green → Grid wall beige E → Lounge black t-shirt → Selfie → Grid wall selfie F → Lounge beige → Beach window selfie G (IDs in HANDOVER.md).
- One-watch reels end with him SAYING: "<Model>, <price> dirhams. Available now in Dubai."
- Every Instagram post also goes to TikTok + YouTube + Threads through Metricool:
  - Reels: TikTok + YouTube short, plus a Threads post under 500 characters.
  - Cards: Threads + TikTok.
  - Stories: Instagram only.
- "Post this" about a watch photo or offer = an Instagram STORY.
- Other dealers' posts are references only: use our own store photos and prices.
- Never: ads, invented specs or prices, phone numbers on images, unblurred serials. He types passwords and makes payments himself.
- Comments:
  - Delete spam, replica and other-dealer promos without asking.
  - Natural replies: don't agree, argue or apologize.
  - Negotiations, complaints and price accusations go to Tarek, with no reply.
- Repo:
  - Work branch claude/amazing-archimedes-nqhbup.
  - CLAUDE.md is append-only.
  - Never commit stories/auto/, course/, or private course text.

## Update 21 Dec 2026 (grid routine, Panda, guide)
- All single-post routines are PAUSED (cards trig_01YH25TDaNDr12P5Mewyvu1E, RM27, Root Beer, LD vs SD, Datejust box, Rainbow, hairspring, remake posts). Feed posting runs ONLY through trig_01PBgp5pyrqgdhEt1fQB4z2S "Grid set of 3" (daily 19:37 Dubai, fires into this chat). Queue: reels/grid_queue.json. It builds Availability → Knowledge → Face, price-checks, shows Tarek the 3, posts in that order only after his OK, then cross-posts via Metricool. If one of the 3 is not ready, nothing is posted. Stories (trig_01VYSQxyZXUc6FTiaDdzUebp) stay free.
- Face reels need a Face-style cover before they count as ready (none built yet).
- Daytona Panda: the AED 132,000 story was a one-off special price. The card stays at AED 140,000.
- Rolex Buying Guide: sales + welcome pages LIVE since 19 Dec; paywall = Whop. Not an open item.

## Update 21 Dec 2026 (grid auto-post)
- Tarek (21 Dec): the grid routine posts each full set of 3 BY ITSELF, with NO confirmation from him. This replaces "Before posting a set, show Tarek the 3 posts and get his OK".
- Order stays Availability → Knowledge → Face. Post only when all 3 are ready.
- Availability card: post it only if its price matches the LIVE Shopify store that day. If not, skip that card (don't change it) and use the next one in the queue. Tell him in one line which card was skipped.
- Face covers: template reels/face_cover/build.py (avatar frame cut-out + 2 store watches, "FORMER ROLEX EMPLOYEE" on top, white headline + yellow bar). A Face reel counts as ready only after Tarek has seen and approved its cover style.
- The grid routine trig_01PBgp5pyrqgdhEt1fQB4z2S fires into the OLD chat session_01VAmQ1VeZJes244cGQDfrLo. Its prompt can only be changed from that chat; it still says "show Tarek and wait". Update it there (or make a new one from this chat when allowed).
- (21 Dec, later) DONE: new grid routine trig_01K5sWPUq2HLUVJ5HvHwokwS (auto-post, daily 19:37 Dubai) fires into THIS chat session_01VAmQ1Xjp8CiVKhcFJ62FDe. Old trig_01PBgp5pyrqgdhEt1fQB4z2S is PAUSED; don't restore it.
- (21 Dec) SELF-CHECK RULE (Tarek): before sending him ANYTHING or posting anything, look at every image/video yourself first: layout balanced (no empty middle), all text inside the safe zone and the grid band, nothing cut off, and every STANDING RULE met (prices vs Shopify, no serials/phone numbers, right brand background, cover style per column). Only send it once it passes.
- Face cover layout (approved direction 21 Dec): 2 store watches big in the centre, him small (head + shoulders) bottom right just above the headline, like his own Face reels.

## Update 21 Dec 2026 (reels sell the watch AND the Rolex Buying Guide)
- Goal of every reel (Tarek 21 Dec): 1) views, 2) watch buyers (DM/WhatsApp), 3) buyers for the Rolex Buying Guide (sales page advancewatchco.ae/pages/rolex-buying-guide, paywall Whop). The guide teaches people to think like a dealer: what makes money and what loses money.
- Main content = his ranking reels and "this Rolex makes / loses money" reels (Face). Develop these first.
- EVERY reel ends with a guide line (spoken + on-screen end card + caption line "📘 Rolex Buying Guide: link in bio"). Order at the end: watch/availability line first, guide line LAST. Never state a guide price unless Tarek gives it.
- Default spoken guide line: "I put every Rolex that makes money, and every one that loses it, in my Rolex Buying Guide. Link in bio." Match it to the topic using the guide chapters (hold value like a rock, full gold that pay you back, Datejust picks that make money, Rolex that lost their value, combinations that hurt resale, what to upgrade to).
- Later (when followers grow): 2 reels a day of each type = 6 posts a day (2 Availability, 2 Knowledge, 2 Face).

## MAIN RULE – GOALS (Tarek 21 Dec 2026, wins over everything else on content)
- Every piece of content aims at 3 goals at once: 1) views, 2) new followers and watch buyers, 3) buyers of the Rolex Buying Guide. Each reel must push all 3.
- Content NEVER stops: build back to back, always have the next sets ready.
- Weekly loop: every week report what worked and what didn't (views, follows, DMs, guide clicks), then double down on the winners: change them a little (new hook, new watches, new background/cover) and repost in the same format.
- (21 Dec) Weekly review moved to THIS chat: trig_0155Gc9QQ7jdcPCbqGjeUeeE (Sun 09:47 Dubai, report + double down). Old trig_01GhkYb5jpQGEPi1CFdWA382 is PAUSED.

## Update 21 Dec 2026 (TEST AND DOUBLE DOWN mechanism – Tarek)
- Try different guide lines (end of reel) and hooks (start of reel) all the time. Every week pull a full report: per reel reach, views, skip rate, watch time, and CLICKS. The line/hook with the most clicks becomes the WINNER: use it on 2-3 reels the next week; all other reels keep testing new lines. A new line that beats the winner replaces it. Same for hooks.
- Clicks: the Instagram API gives no per-reel bio-link clicks, so each guide line ends with a comment keyword ("Comment GUIDE") and we count keyword comments per 1,000 reach, plus Shopify sessions on /pages/rolex-buying-guide per day. Reply to keyword comments with the guide link pointer (bio).
- Bank, plan and results log: reels/tests/cta_hook_tests.md. The weekly review routine trig_0155Gc9QQ7jdcPCbqGjeUeeE runs this.

## Update 21 Dec 2026 (avatar only, no filming)
- Tarek will NEVER film. Every Face video is made by HeyGen with his avatar from a script (rotate looks per looks_used.txt). reels/scripts/face_scripts_v1.md = 10 avatar scripts.
- Before ANY HeyGen credit is spent: tell him the exact cost and wait for his yes, every time (credits 21 Dec: 478 left, reset 10 Jan 2027).
- Learned 21 Dec: reposting the same summer script flopped even with his real face (30 Nov: 16.8K). Avatar videos use NEW scripts in the summer layout (insider kicker, numbered items, bar charts, karaoke captions).

## Update 21 Dec 2026 (avatar looks to use)
- Tarek: use ONLY looks 1,2,3,6,7,8 of the sheet reels/avatars/avatar_looks_sheet.jpg = Pool & sofa A 7d666e0f…, Lounge green 5accb4bd…, Grid wall beige E 215bf293…, Grid wall selfie F 16428a88…, Lounge beige a638485b…, Beach window selfie G d7636290…. NOT Lounge black t-shirt or Selfie. Rotation in that order, never the same twice in a row.
- Look E is ON HOLD: its training clip starts with him holding the mic in both hands and has an angle change. The laptop chat is making a clean clip ("Avatar E clean.mp4" on his Desktop); Tarek uploads it to HeyGen himself (uses 1 digital-twin slot, ask first). Skip E until the new look exists.

## Update 21 Dec 2026 (everything runs from THIS chat session_01VAmQ1Xjp8CiVKhcFJ62FDe)
- Tarek moved all work from chat 04 to this chat. Active here: grid auto-post trig_01K5sWPUq2HLUVJ5HvHwokwS (19:37), VIDEO stories + comments trig_013i8qSJFBHXWY71KsnHv466 (12:17), remake build trig_0197T3m6DHvEtNbgH3LUcmXC (05:52), weekly review trig_0155Gc9QQ7jdcPCbqGjeUeeE (Sun 09:47). PAUSED in chat 04: stories trig_01VYSQxyZXUc6FTiaDdzUebp, remake build trig_01776SmksZYDY2KJWCoJfivu.
- Stories are now VIDEO stories: stories/video/day<K>_<n>.mp4 (8 s, animated from the AVAILABLE card, no music) built by stories/video/build_video.py; Windsor create_story takes video_url (MP4, 3-60 s). Card .jpg is the fallback. If a price changes: re-render card AND video.

## Update 22 Dec 2026 (scheduled tasks can't fire into the main chat)
- Since 21 Dec (after this chat was limited to trusted devices), EVERY scheduled task that fires into session_01VAmQ1Xjp8CiVKhcFJ62FDe fails with ACCESS_DENIED: the 21 Dec 19:37 grid set and the 22 Dec 05:52 remake build did not run. Scheduled tasks must fire into chat 04 (session_01VAmQ1VeZJes244cGQDfrLo), which still works. Remake build trig_01776SmksZYDY2KJWCoJfivu re-enabled in 04 (22 Dec).
- Video stories v2 (Tarek's design 22 Dec): stories/video/build_v2.py → v2_day<K>_<n>.mp4 (watch first, then Brand new / Box & papers / 5-year warranty pop under the watch, AED then USD price rolls up, AVAILABLE NOW + CTA, 12 s, no music). NOT approved yet: post card images until he approves. The old v1 videos (day*.mp4) are rejected; never post them.
- Chat 04 handover (21 Dec): comments waiting for Tarek, no reply yet: @hanifloonat, @rajnisharora711, @aokbrooklyn. Video access chat archived 22 Dec (avatar E clip still needed from his phone).

## Update 22 Dec 2026 (video stories v3 APPROVED)
- Tarek approved video story v3: stories/video/build_v3.py → stories/video/v3_day<K>_<n>.mp4 (13 s, no music). Each box pops in front of the watch then slides to its place on the AVAILABLE card (Condition → Included → Warranty/Brand → AED rolls up → USD rolls up → big "AVAILABLE NOW" pill + CTA); last frame = the card. Stories now post these videos (create_story video_url). If a price changes: rebuild that video (python3 build_v3.py day<K>_<n>) AND re-render the card. v1 (day*.mp4) and v2 (v2_*.mp4) are rejected; never post them.

## Update 22 Dec 2026 (schedules moved to chat 04, posts spaced)
- Why posts stopped 21-22 Dec: every schedule fired into the main chat (session_01VAmQ1Xjp8CiVKhcFJ62FDe), which scheduled tasks can't reach (ACCESS_DENIED). They are now in chat 04 (session_01VAmQ1VeZJes244cGQDfrLo):
  - Grid set trig_01HXmPYnxbE4JbFJXLAvKCQd: card 17:37, Knowledge reel 19:37, Face reel 21:37 Dubai (Tarek: 1-2 h between posts).
  - Video stories v3 + comments trig_01N5tXax61irXCVGgaqFv5tw (12:17).
  - Weekly review trig_01Rd3VukwmDdEg1WXKQupcNV (Sun 09:47). Remake build trig_01776SmksZYDY2KJWCoJfivu (05:52).
  - Disabled (main chat, dead): trig_01K5sWPUq2HLUVJ5HvHwokwS, trig_013i8qSJFBHXWY71KsnHv466, trig_0197T3m6DHvEtNbgH3LUcmXC, trig_0155Gc9QQ7jdcPCbqGjeUeeE.
- Never create a schedule that fires into the main chat.
- 22 Dec set posted by hand: Panda card 18103510718659287, Saros 18107566319382514, Airport 17919256743581193 (+ Metricool TikTok/YouTube/Threads).

## Update 23 Dec 2026 (new main chat session_01VAmQ1Vt3R586jE4Au4i3WU)
- All schedules now fire into this chat (delivery tested OK 23 Dec): grid set trig_01VY2ysgtX2f8RGaBAXGppTu (17:37/19:37/21:37), video stories + comments trig_01GcHvM4MW9SN8r2VagL3ruZ (12:17), remake build trig_01PrK4GPndDTXAQjWGv7sqwg (05:52), weekly review trig_01KKyLtiRVuaVSsUPyykt5NQ (Sun 09:47).
- PAUSED, don't restore: trig_01HXmPYnxbE4JbFJXLAvKCQd, trig_01N5tXax61irXCVGgaqFv5tw, trig_01776SmksZYDY2KJWCoJfivu, trig_01Rd3VukwmDdEg1WXKQupcNV (chat 04) and the chat 05 ones.
- Double down: the airport remake got 75K views in its first day. Face queue is ordered by the original's views; each remake caption has its own guide line (guide_line in reels/grid_queue.json).
- remake_never_buy_retail is on hold (needs_price_ok): boutique/market prices are from the old summer script.

## Update 23 Dec 2026 (handover to "Advance Watch 05")
- Full handover: HANDOVER.md (rewritten 23 Dec): every video with HeyGen ids, Instagram numbers, double-down plan, grid queue, build steps, open items.
- New Knowledge reel pepsi_1954 (reference script, his voice + face, look F 3bc63f65111c38d65b0dcfd09d5ece29) is ready and queued after patek_japan_part1. Next avatar look: Lounge beige, then G, then A.
- Knowledge reels now carry his face in the bottom-right corner (template reels/pepsi_1954/build.py). History reels without his face got only 2-6K views.

## Update 23 Dec 2026 (full history + plan to 15 Jan, chat "Advance Watch 05 N")
- Everything about his Instagram is in reels/FULL_HISTORY_05.md (orders, plans, insights, all scripts, status, open items). Don't ask him to repeat any of it.
- Day-by-day plan 24 Dec to 15 Jan: reels/grid_queue.json → plan_to_15_jan. Never leave a day empty: pull forward the next finished reel.
- Tarek 23 Dec: "Reels should not stop. It should be going back to back... I should have reels planned till mid-January at least."
- Waiting on him: HeyGen yes (first new reel 31 Dec), boutique/market prices, Land-Dweller vs Sky-Dweller reel (prices no longer equal: 85,000 / 89,500).

## Update 27 Dec 2026 (story style B, two guide reels)
- Tarek picked story style B (dark luxury, 7 s): stories/video/styles.py → stories/video/vb_day<K>_<n>.mp4, posted by trig_01GcHvM4MW9SN8r2VagL3ruZ. v3 videos are retired. Price change: `python3 styles.py B day<K>_<n> vb_day<K>_<n>.mp4` + the card.
- "6 Rolex lost their value" posted 27 Dec (media 18127160881945367). Its positive twin "5 always going up" = reels/going_up_reel, approved with cover B, first in the Face queue for 28 Dec 21:37. remake_always_going_up is replaced: don't post it.

## Update 28 Dec 2026 (comment replies, Tarek's words)
- "Guide" comments (also LIST / NEXT / Link): "@username Just sent you the link in your DMs! 📥". Then give Tarek the usernames: he sends the DMs himself.
- Negative comments and opinions: NOT the DM line any more. Reply to what they say, always positive, never argue. If it is about prices: prices vary from time to time and from area to area, demand can be different from one time to another, that is why it is important to always have an update of the market.

## Update 28 Dec 2026 (SOLD stories)
- Tarek wants a SOLD story every 2 days (2-3 a week): the watch, then a SOLD stamp lands on top, a different watch every time. Built: stories/video/sold.py (`python3 sold.py day<K>_<n> sold_<name>.mp4`), 7 s, no price, no music.
- Design approved by Tarek 28 Dec ("yes that is good").
- He asked for random picks from past posts. Only stamp watches that were REALLY sold: names from Tarek (or a paid Shopify order). Never mark an unsold watch as sold. List + log: stories/video/sold_log.json; empty list = no SOLD story.

## Update 28 Dec 2026 (guide pitch at the end of one-watch reels)
- Tarek: offer the guide the usual way (pitch "We're real dealers... comment GUIDE, and we'll send you the link" with the moving guide screens). In a one-watch reel, replace "If you're wondering how we know this" with a line about the watch: "This is one of the most demanded Rolex watches, and one you can make money with." Only for watches where that is true. Example: reels/remakes/sky_dweller_bezel (voice.py + build.py reuse the pitch for free).

## Update 30 Dec 2026 (examples = only that section)
- When Tarek asks for an example of a change, send ONLY the exact section he is talking about (a short clip of those seconds), never the whole video.

## Update 30 Dec 2026 (guide reply wording)
- Guide comments (GUIDE / ROLEX / LIST / NEXT / Link) now get: "@username Just sent you the link in your DMs! 📥 Check your hidden messages too." Tarek still sends the DMs himself: always give him the usernames.

## Update 31 Dec 2026 (reel endings + avatar size)
- Reels cut right after the last spoken word ("...we will send you the link"). No pause or held screen at the end (top10_trials/build.py TAIL=.25).
- Avatar is never full screen: small, faded cut-out in the bottom corner with a Rolex store background behind, as usual. No face at the end.

## Update 31 Dec 2026 (link in bio ending, January trials)
- Tarek: the guide goes in ALL trial reels and all of them end with "link in bio", not "Comment guide". Ending visuals = his profile, a tap on the bio link, the Links screen with The Rolex Guide highlighted and Our Website dark, then the guide page: reels/top10_trials/biolink.py (on by default in build.py). Old reels get it with reels/top10_trials/repeats.py (0 credits, his existing voice).
- Trials 2 to 9 Jan: reels/grid_queue.json, trials_jan (17 reels, each with its own scheduled task).
- Avatar, when it is already paid for: small faded cut-out in the corner for the ENTIRE video, ending included (corrects "No face at the end").

## Update 31 Dec 2026 (winner style for all trials, clear guide part)
- Tarek: rebuild his most viewed reels IN THE SAME STYLE that got the views, change only a bit inside. Engine: reels/top10_trials/win.py (`REEL=<name> python3 win.py OUT.mp4`), content in win_reels.py: dark boutique, white + mint title, big watch, #number, price pill, one-word captions (look of "5 best Datejust", 3 Dec).
- NEVER hide watches with "?" signs, black shapes or blur, in the hook or on the cover. Show about 3 real watches of the topic; they don't have to be the exact ones in the video, but must fit the title (no Pepsi under "never buy at retail").
- The guide part must be clear, about 15 s: want to learn more, we have a guide, which watch to buy, which to avoid, what makes you money, what costs you money, link in our bio. One shared recording: reels/top10_trials/guide_voice/ (cut from his own voice). Reuse it in every reel.
- NO new voice or credits when existing recordings can be cut and reused.

## Update 31 Dec 2026 (all reels on 4 places again)
- Tarek upgraded Metricool. EVERY reel, normal AND trial, goes to Instagram + TikTok + YouTube Shorts + Threads, even if it is a duplicate. Replaces "No Metricool" and "trials are not cross-posted". Steps: reels/POSTING.md; helper: reels/crosspost.py NAME. Cards: Instagram + Threads + TikTok. Stories: Instagram only.
- Posts missed 23 to 31 Dec are listed in reels/grid_queue.json, metricool_backlog (send only if he says so).

## Update 31 Dec 2026 (5 hours between reels)
- Tarek: slow down. At least 5 HOURS between any two reels, trials and normal reels counted together, on all platforms. Replaces every older pace rule (3 a day at 2 h, 4 h gaps, sets of 3). Slots (Dubai): 10:17, 15:27, 20:37. Full list: reel_schedule in reels/grid_queue.json (1 to 11 Jan). New reels take the next free slot at the end. Card 17:37 and stories 12:17 unchanged.

## Correction 31 Dec 2026 (Windsor, not Metricool)
- The plan Tarek upgraded is WINDSOR (Basic), not Metricool (free, at its limit). TikTok, YouTube Shorts and Threads go through Windsor once he connects them there; steps in reels/POSTING.md. Do not use Metricool. Windsor also holds redeye_army and padel.covr: always use the Advance Watch account id (Instagram 17841447657748130).

## Update 31 Dec 2026 (Windsor first, free Metricool as extra)
- Tarek: all posting through Windsor; Metricool's free 20 a month as an extra from January. Metricool counts EACH APP as 1 (one reel on 3 apps = 3), so about 6 reels a month on 3 apps. Rules: reels/POSTING.md step 5b; count: metricool_free in reels/grid_queue.json.

## Update 1 Jan 2027 (the guide at the end of EVERY reel)
- Tarek: every reel and trial, already built ones too, ends with about 10-15 s of the Rolex Buying Guide and "link in our bio" (video and caption). No reel goes out without it; the Datejust 5 checks reel (88.9K views in 17 h) had none. Same saved voice, no new credits, but each ending looks different. This replaces "remove it from the Patek video".
- Windsor plan = 3 apps (Instagram, TikTok, YouTube), up to 75 accounts. TikTok + YouTube connected 1 Jan. Threads only through free Metricool, normal reels only. Steps: reels/POSTING.md.

## Update 2 Jan 2027 (guide push 2 to 7 January)
- Tarek: from 2 until 7 January push the 2027 vs 2026 Rolex retail prices in reels and stories, and push the guide as much as possible. This goal comes first. Plan: GUIDE_PUSH in reels/grid_queue.json.
- Order in every price reel and story: real screens from our website (phone, then laptop) with the real prices 2026 / 2027 / market, then "join our guide" (1st time), then what the guide teaches (which watch to buy, which makes money, which to stay away from, the prepared first Rolex lists), then "join our guide, link in bio" (2nd time, at the very end).
- Label "Rolex retail 2026 / 2027", never "Dubai prices". Only the Daytona 126500LN and the Batman Jubilee 126710BLNR are shown open; other watches stay clear, their prices locked. Never push his guide recordings (public repo).

## Update 2 Jan 2027 (price reels g28: his exact script, iPhone)
- Tarek writes the scripts: use them WORD BY WORD, grammar fixes only. Never say "we work directly with the authorized dealer"; say "We were the first to get the updated 2027 Rolex price list".
- When he talks about the guide, show ONLY his recording of the guide, the exact section he names, inside an iPhone shape (not a square). No watches playing around it.
- Blur the prices only in the 2026 vs 2027 section, except the example watch. Names and section titles stay clear. Other sections can show prices.
- Join now = tap on the bio link, The Rolex Guide row, then the gold JOIN NOW button on the guide page (guide price removed). Engine: reels/top10_trials/g28.py. His recordings are never pushed.
- TikTok, YouTube and Threads: only ONE reel at a time, never two together (Tarek 2 Jan), even when two go out on Instagram at once.

## Update 2 Jan 2027 (watch check reels)
- Guide part of the check reels also says and shows the new 2027 prices next to the 2026 prices, so people can compare and understand the market (reels/top10_trials/guide_voice2, 0 credits).
- Check points may repeat between reels: Datejust = bracelet, crown, date, guarantee card; Submariner = bezel, crown, guarantee card; Daytona = chronograph, crown, guarantee card. Voices: five_make.py; list of checks per reel: checks=[...] in win_reels.py.
