# How every reel goes out (Tarek 31 Dec 2026: Instagram + TikTok + YouTube Shorts + Threads, normal reels AND trials, duplicates are fine)

If Tarek asked in the chat to stop or change something, follow that instead.
0. Read HOLD in reels/grid_queue.json first: it can stop posting for a day.
1. Queue: reels/grid_queue.json. Stop if this item already has a media_id.
   SPACING (Tarek 31 Dec): the last reel or trial on Instagram must be at least 5 hours ago. If not, use send_later to come back when it is. Slots 10:17, 15:27, 20:37 Dubai (reel_schedule in the queue).
2. Files reels/publish/NAME_reel_9x16.mp4, NAME_cover_9x16.jpg, NAME_caption.txt. Use raw GitHub URLs pinned to the latest commit; md5 must equal the local files.
2b. GUIDE RULE (Tarek 1 Jan): look at the last 12 seconds of the video and the caption: both must have the Rolex Buying Guide and "link in our bio". If not, do not post, add it first (top10_trials/repeats.py, 0 credits).
3. Do the price rule written in the scheduled task. Otherwise the caption goes out unchanged. No music.
4. Instagram: Windsor execute_action create_video_post, connector instagram, account 17841447657748130, params video_url, cover_url, caption, plus:
   - TRIAL: trial_params {"graduation_strategy":"MANUAL"}, never as a normal reel.
   - NORMAL: share_to_feed true, no trial_params.
   On a timeout do NOT post again: check recent media with get_data.
5. Only after Instagram worked: TikTok and YouTube through WINDSOR (connected 1 Jan 2027): tiktok_organic account _000n6cNnaa9ZltzOUIZOaPZwank20BXPh7Q, youtube account 310608. `python3 reels/crosspost.py NAME` prints connector, action and params. Never another brand's account (Windsor also holds redeye_army and padel.covr, and more Redeye accounts may come). On a timeout check get_action_history before any retry. If one place fails: log it in metricool_backlog.items and tell Tarek in one line.
5a. ONE AT A TIME (Tarek 2 Jan 2027): TikTok, YouTube and Threads get only ONE reel at a time. If two reels go out on Instagram together, cross-post one now and the other at least 5 hours later.
5b. THREADS is not in his Windsor plan (3 apps). Use free Metricool: 20 a month, 1 per reel, NORMAL reels only. Trials skip Threads. Keep the count in grid_queue.json metricool_free.used. `python3 reels/crosspost.py NAME 2027-01-01T20:50:00 threads` prints the JSON for createScheduledPost (blogId 8141175, time = now + 10 min). At 20 used, skip Threads.
6. Write media_id, permalink, time and crosspost ids in the queue; commit, push.
7. TikTok: AI label on (is_ai_generated true), because the voice is AI made and TikTok requires the label.
8. One short line to Tarek. Normal reels: remind him of the Dubai location tag.
Cards: Instagram, then tiktok_organic (no Threads) create_photo_post {photo_urls, title = first caption line, caption, auto_add_music false, is_brand_organic true}. YouTube takes no images. Stories: Instagram only.
