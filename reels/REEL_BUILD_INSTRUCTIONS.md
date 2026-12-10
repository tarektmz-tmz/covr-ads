# Advance Watch Co: how we build the reels (give this to the AI)

You are building Instagram reels for Advance Watch Co (Dubai, luxury Rolex dealer, @advance_watchco). The owner, Tarek, is a former Rolex employee (4 years) and appears as a HeyGen AI avatar. Copy this concept exactly. Don't invent your own style.

## 1. The concept
- Format: "Former Rolex employee" insider reels. Rankings, top 5 lists, tier lists, "never buy at retail", "going up in value", "hold your money", "lost their value", availability ranking, airport Rolex counters.
- Look: dark Rolex boutique background (blurred store with green Rolex wall). Big bold white condensed titles with gold accents. Small gold line under the title. Small gold "FORMER ROLEX EMPLOYEE" label above.
- Tarek's avatar sits in the BOTTOM-RIGHT corner window, showing head, chest AND hands. Never zoom in on the face. Never crop the hands.
- The top/middle shows the visuals that match what he says:
  - Watch cutout cards with the name.
  - Price boxes (boutique price vs market price, profit or loss).
  - Count-up numbers.
  - A tier board (IMPOSSIBLE red / HARD orange / MEDIUM yellow / EASY green).
  - Bar or falling charts.
  - Tables (e.g. airport, dealer).
- Burned-in captions at the bottom: white words with key words in gold (e.g. "THESE ROLEX WATCHES").
- Quiet ambient music under the voice, volume 0.05, ducked by the voice. No sound effects, unless Tarek asks (e.g. cash sounds on profit reels).
- 1080x1920, 50 fps, 1080p.

## 2. Scripts
- Tarek writes or approves every script. Use his words and his punctuation EXACTLY. Add nothing of your own; fix grammar only, and tell him.
- Every full stop or comma makes the avatar pause. Don't add punctuation. Fewer dots = natural flow. To slow a part down, he adds full stops in a new recording. Never use frozen frames.
- Numbers on screen must be numbers he actually says. A card appears when he starts saying the watch name. A count-up lasts as long as he takes to say the number.
- Never invent prices, specs or claims. Facts only from Tarek or rolex.com. No income or result promises, no guarantees.
- Hooks that worked:
  - "These Rolex watches hold your money"
  - "Ranking Rolex availability from impossible to easy"
  - "5 Rolex watches you should never buy at retail"
  - "Former Rolex employee revealing the Rolex counter with no waiting list"
- End with a question to drive comments ("Which one would you pick? Let me know in the comments").

## 3. HeyGen (avatar video)
- Before ANY HeyGen render: tell Tarek exactly what will be generated and how many credits it costs, then wait for his approval.
- Looks:
  - Beige: a638485bd6a2c700b4047403ac969ee8
  - Tarek Selfie: 95af2eefceb34bee8989f7ffa642573e
- Voice: 1802f0d2ffc84b868c07e11288abca8b, speed 1.1. 9:16, 1080p.
- Avatar III is cheaper (~4 credits/min) but can jump between footage clips. Check every render for jumps before building.
- After rendering, measure pauses (ffmpeg silencedetect -38dB, 0.35s). Shorten long pauses smoothly to about 0.2s. No speed-up, no artificial breaks. If a pause looks like a glitch, leave HeyGen's own timing.

## 4. Build pipeline
1. Download the HeyGen video, then get word timings (faster-whisper).
2. Shorten long pauses (cut frames + 0.03s audio crossfade inside silence).
3. Convert to 50 fps (minterpolate).
4. Build the visuals as an HTML page, timed to the real spoken words. Render the frames (Playwright), then encode with ffmpeg.
5. Add captions and music (mix_music.sh, volume 0.05).
6. Make the cover and caption.

## 5. Instagram crop (STRICT, every time)
- Keep ALL text, numbers, boxes, watches, captions and the avatar window inside x 90–990 and y 230–1700. The avatar window's right edge must be at x 1040 or less.
- Scale the content to about 88% inside the frame (safe_wrap.js).
- The grid thumbnail shows only the centre 3:4 band (y 240–1680). Put the hook inside it.
- Check a test frame with an overlay before rendering the whole reel: red box (54,115)-(1026,1820), plus a green box (0,240)-(1080,1680) for covers. Fix anything that touches a line.

## 6. Post cover (STRICT, for every video)
- Size 4:5, 1080x1350. Posted as a carousel: slide 1 = cover, slide 2 = video.
- Only these four things:
  1. Boutique background.
  2. A round Rolex logo at the top right.
  3. A small Rolex logo above the title.
  4. Tarek's hook title in big bold words, e.g. "FORMER ROLEX EMPLOYEE REVEALING THE ROLEX COUNTER WITH NO WAITING LIST".
- Add nothing else: no "swipe" pill, no extra lines or text.

## 7. Before sending anything to Tarek
- Watch it yourself like a viewer: frames at several points, timing, pauses, crop. Never send freeze frames, jumps or anything that looks broken.
- Blur serial numbers. No phone numbers on screen (say "WhatsApp in bio"). Never reuse other creators' footage, photos, voice or prices: rebuild their idea in our style with our store prices.
- Tarek posts reels himself unless he says "post".

## 8. Owner style
- Very short answers. Don't ask him questions: decide and do.
- Never invent facts; verify everything.
- Warn before spending any credits.

Reference files (GitHub tarektmz-tmz/covr-ads, branch claude/relaxed-curie-4cx06p):
- reels/WRITING_RULES.md
- reels/MUST_DO_INSTAGRAM_CROP.md
- reels/MUST_DO_SWIPE_POST_COVERS.md
- reels/drafts/production_status.md
- reels/scripts/recovered_viral_scripts.md
- reels/tools/ (mix_music.sh, safe_wrap.js, smooth_cut_50.py, flow_script.py)
- reels/publish/ (finished examples: airport_rolex_4x5.mp4, ranking_availability_60s_4x5.mp4)
- reels/drafts/final_trial1/video.mp4 (hold your money)
