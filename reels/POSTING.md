# How every reel goes out (Tarek 31 Dec 2026: Instagram + TikTok + YouTube Shorts + Threads, normal reels AND trials, duplicates are fine)

If Tarek asked in the chat to stop or change something, follow that instead.
1. Queue: reels/grid_queue.json. Stop if this item already has a media_id.
   SPACING (Tarek 31 Dec): the last reel or trial on Instagram must be at least 5 hours ago. If not, use send_later to come back when it is. Slots 10:17, 15:27, 20:37 Dubai (reel_schedule in the queue).
2. Files reels/publish/NAME_reel_9x16.mp4, NAME_cover_9x16.jpg, NAME_caption.txt. Use raw GitHub URLs pinned to the latest commit; md5 must equal the local files.
3. Do the price rule written in the scheduled task. Otherwise the caption goes out unchanged. No music.
4. Instagram: Windsor execute_action create_video_post, connector instagram, account 17841447657748130, params video_url, cover_url, caption, plus:
   - TRIAL: trial_params {"graduation_strategy":"MANUAL"}, never as a normal reel.
   - NORMAL: share_to_feed true, no trial_params.
   On a timeout do NOT post again: check recent media with get_data.
5. Only after Instagram worked, the other 3 places through WINDSOR (main tool, Tarek 31 Dec). get_connectors: which of tiktok_organic, youtube, threads have the Advance Watch account connected? `python3 reels/crosspost.py NAME` prints connector, action and params for each; run execute_action with that connector's own account id. Never another brand's account (Windsor also holds redeye_army and padel.covr). On a timeout check get_action_history before any retry. A place that is not connected: NORMAL reels from 1 Jan may use free Metricool for it (step 5b); trials and cards skip it. Whatever is skipped goes in metricool_backlog.items, no message to Tarek about it.
5b. Free Metricool = extra only. 20 a month, resets on the 1st, and EACH APP COUNTS AS 1 (one reel on 3 apps = 3), so about 6 reels a month on 3 apps. Keep the count in grid_queue.json metricool_free.used. `python3 reels/crosspost.py NAME 2027-01-01T20:50:00 tiktok,youtube` and again with `threads` print the JSON for createScheduledPost (blogId 8141175). Never use it for a place that Windsor already did.
6. Write media_id, permalink, time and crosspost ids in the queue; commit, push.
7. TikTok: AI label on (is_ai_generated true), because the voice is AI made and TikTok requires the label.
8. One short line to Tarek. Normal reels: remind him of the Dubai location tag.
Cards: Instagram, then Windsor threads create_image_post {image_url, text under 500 characters} and tiktok_organic create_photo_post {photo_urls, title = first caption line, caption, auto_add_music false, is_brand_organic true}. YouTube takes no images. Stories: Instagram only.
