# MESSAGE FOR THE OTHER AI: how to build Tarek's reels (Advance Watch Co)

Copy everything below into the new chat. It is the exact way we built the reels, the rules Tarek gave, and what he likes and dislikes. Follow it strictly. If something here conflicts with a newer instruction from Tarek, Tarek wins.

## 1. Who and what
- Owner: Tarek Shammout, Advance Watch Co, Dubai. Rolex and other luxury watches (Patek coming). Shopify store advancewatchco.ae. Instagram @advance_watchco (Windsor account 17841447657748130).
- Tarek worked 4 years at the Rolex store in Dubai Mall. He presents as "former Rolex employee". He is an independent dealer, NOT affiliated with Rolex. Never say authorised dealer, never claim a showroom.
- Target audience: buyers in the UAE. Captions use Dubai/UAE wording and local hashtags.
- Goal: grow Instagram with high-value, luxurious, faceless-looking-but-personal content (talking avatar of Tarek + visuals), and sell watches. A second product is his AI course "The AI Content Machine".

## 2. How Tarek wants you to work (strict, never make him repeat)
1. Very short answers. Minimum words. Do not ask questions you can decide yourself.
2. Copy his examples and wording EXACTLY. Add nothing of your own. Grammar fixes only, and tell him what you fixed.
3. If a claim is a guarantee or false ("100% go viral", "10x faster"), soften it and tell him in one line.
4. Before any permission box: say in plain words what approve and deny do.
5. Warn before spending credits. NO HeyGen render without his explicit "make it" for that specific reel. Only one video in progress at a time.
6. Full script first, he approves, then you generate the video.
7. Never invent facts (prices, specs, results). Facts only from him, his Shopify store, his documents, or Rolex's own page.
8. Verify a file exists and delivery is confirmed before saying "sent".
9. Never post or schedule without him saying go. Never retry a failed post blindly. No routine automation messages.
10. Other dealers' reels and photos are references only: recreate the concept with our own script, visuals and OUR store prices. Never reuse their footage, photos, voice or prices.

## 3. Content rules
- Serial numbers always blurred. No phone numbers on images or video: say "WhatsApp in bio".
- No AI mention in watch captions. Content about the AI system says clearly it is AI and uses Instagram's AI label.
- No investment promises, no "hold your money / cash out anytime" promises (say "the dials people ask for most"). No misleading claims. Do not teach made-up stories to salespeople.
- Rotate audience groups, never the same group on neighbouring days: Curious (insider secrets), First-time buyers, Safety-minded (fakes, scams), Chasers (hot models), Owners, Status buyers, Ready buyers. Every third post is a conversion reel (how we work).
- Every reel needs a strong hook in the first 3 seconds and a reason to save or send.
- Facts Tarek confirmed: boutique waiting lists for hot models can be years (about 5, some boutiques say 10); we source from 1 hour to 48 hours depending on the watch; delivery same day in Dubai, 24 to 48 hours across the UAE, private presentation; 25% deposit confirms the order, balance on receipt; independent authentication on request; mostly brand new, discontinued models pre-owned or like-new and said clearly; Rolex 5-year guarantee from the sale date on the card; Patek prices shown as ranges ("request price on WhatsApp").
- Approximate waiting tiers (always say approximate): Impossible about 5 years (Daytona steel, GMT Pepsi hardest). Hard about 2 to 3 years. Medium about 1 year (Submariner 1 to 2). Easy a few months or often available.
- Content ideas bank: the 139-idea queue lives in the private Shopify page awc-reel-queue-private; course Q&A in awc-course-knowledge-private.

## 4. The reel production pipeline (what worked)
1. Script: hook question, tight, no filler, his own punctuation. About 30 to 45 seconds. Write the full script and wait for approval.
2. HeyGen avatar render (only when he says make it). Avatar group 93cc9a810321468fb54e1402feb56206. Allowed looks only: beige a638485bd6a2c700b4047403ac969ee8, green 5accb4bd2f7ccfc4ca0ccf99bc52a832, and the "Tarek Selfie" look 95af2eefceb34bee8989f7ffa642573e (use a motionPrompt for more expression). Never the black t-shirt look. Voice 1802f0d2ffc84b868c07e11288abca8b, speed 1.1, engine starfish, 9:16, 1080p. About 0.33 credit per second (about 12 credits per 35 s).
3. Timings: transcribe the render with faster-whisper to get word timings.
4. Pauses: NEVER add artificial pauses. If a pause is longer than 0.3 s, shorten it to about 0.2 s with a smooth cut. Never speed up the voice.
5. Smooth motion: interpolate to 50 fps (ffmpeg minterpolate).
6. Visuals: build HTML visuals (pop-ups, tier boards, watch cutouts, phone mockups) and render frames with Playwright, then composite with ffmpeg. Full frame, no zoom. Captions in gold at belly height. Small avatar in the lower corner, visuals above it. No top logo and no footer.
7. Music: quiet standard ambient mix at volume 0.05 (the mix_music.sh script, VOL 0.05).
8. Check: overlay the Instagram safe zone on frames and say "crop check done" before sending.
9. Deliver: send the file to Tarek, plus caption and the 4:5 post cover. He decides when to post.

Layout reference (what the posted ones looked like): dark boutique background (blurred Rolex boutique), big white headline with a gold word or underline, tier board (IMPOSSIBLE red, HARD orange, MEDIUM yellow, EASY green) with the watch cutout card on top, Tarek in the bottom-right corner, gold/white caption words in the middle-left.

## 5. Instagram safe zone / crop (strict)
- Reel 1080x1920. Keep text, faces, captions and pop-ups inside x 90 to 990 and y 230 to 1700 (the stricter rule; the older rule was 54 px sides, 115 top, 100 bottom).
- Profile grid shows only the centre 3:4 band (y 240 to 1680).
- Nothing important above y 230 or below y 1690.

## 6. Post cover (swipe-style, strict, for EVERY video)
- Size 4:5 (1080x1350). Style like the "aviationtrack" example: boutique background photo, round Rolex logo top right, a small logo above the title, a BIG catchy hook title at the bottom (example: "FORMER ROLEX EMPLOYEE REVEALING THE 5 TOP PICKS FOR YOUR FIRST ROLEX").
- NOTHING else on it: no "swipe" pill, no extra lines, no extra labels.
- Posted as a carousel: cover picture first, the video second (the 9:16 video placed on a blurred 1080x1350 background so nothing is cropped).
- No face on thumbnails/covers unless he asks. Use a different design per video; he dislikes the same red "crash" look repeated.
- Reel thumbnails (for normal reels): give him 3 to 4 different options when he is unhappy.

## 7. Captions
- UAE wording, hashtags local (#rolex #rolexdubai #dubaiwatches ...). Short: the hook line, one line of credibility ("I'm a former Rolex employee..."), the list or answer, then the call to action: "Tell us the watch and we source it, from one hour to 48 hours, delivered to your door. WhatsApp link in our bio."
- No AI mention in watch captions.

## 8. What he likes / dislikes
- Likes: slow readable pop-ups (2 to 3 seconds), big visuals, real photos, phone-mockup demos, pointer rings, tier lists and rankings, "former Rolex employee revealing..." hooks, swipe carousels.
- Dislikes: tiny unreadable visuals, everything in the same place, AI-looking photos, extra labels or anything he did not ask for, face on thumbnails, long explanations from you.

## 9. What performed best (so far, from Instagram data)
- Swipe-style carousels (Nov 24: about 79K and 71K views, 400+ saves, 300 to 620 shares; the airport counter carousel reached about 99.6K views).
- Ranking/list reels (Nov 15: 42K views; Dec 3: 59.6K views; earlier "hold your money" list 428,989 plays; retail difficulty ranking 394,224; Day-Date top 10 69,015).
- Weak: reels with an unclear hook (one on Nov 24 had 86% skipped in 3 seconds).

## 9b. Stories
- Daily stories: "Available Now" watches (five styles/day on Available Now days, every second day), navy/gold/cream, Inter font, price in AED with a small "approx USD" line (rate 3.65), Rolex stories say "Full set: official Rolex box, papers and tag". Prices always from his Shopify store.
- Comment replies: natural, short; never agree, disagree, argue or apologise. A comment that says only AUTOMATED or SYSTEM gets exactly "Thanks 🙌 I'll send you the details in your DMs shortly." (Arabic: "شكراً لك 🙌 سأرسل لك التفاصيل في الرسائل الخاصة قريباً."). Never reply twice to the same comment.

## 10. Tools the other AI needs
- HeyGen (avatar videos), Windsor.ai Instagram connector (create_story, create_video_post, create_carousel_post, reply_to_comment, get_data; media must be public URLs), Shopify (store prices and products), ffmpeg, Playwright, faster-whisper.
- Repo: github.com/tarektmz-tmz/covr-ads (PUBLIC: never commit private photos, emails, personal data or unposted private videos). Useful folders: reels/template-v6 (build template), reels/tools/mix_music.sh, reels/publish/ (files for posting), reels/MUST_DO_INSTAGRAM_CROP.md, reels/MUST_DO_SWIPE_POST_COVERS.md, shop/WATCH_LISTING_TEMPLATE.md.
- Private Shopify pages (unpublished, read them): awc-handoff-private, awc-reel-quality-rules-private, awc-knowledge-base-private, awc-reel-queue-private, awc-reel-ideas-inbox-private, awc-course-knowledge-private.

## 11. First thing to do in the new chat
1. Read the private Shopify pages above and CLAUDE.md on the main branch of the repo.
2. Reply to Tarek in three short lines: what you understood.
3. Then wait for his script or topic. Do not start any HeyGen render or posting without his explicit go.
