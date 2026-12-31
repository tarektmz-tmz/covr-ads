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
5. Only after Instagram worked: `python3 reels/crosspost.py NAME` prints a date and two JSONs. Send each with Metricool createScheduledPost (blogId 8141175). Never send the same one twice: check getScheduledPosts first if unsure.
6. Write media_id, permalink, time and crosspost ids in the queue; commit, push.
7. Next time you are awake, check the last cross-posts with getScheduledPosts: PUBLISHED = done. "Could not upload video thumbnail" on YouTube is only a warning. "account limit" = tell Tarek and add the reel to metricool_backlog.items.
8. One short line to Tarek. Normal reels: remind him of the Dubai location tag.
Cards: Threads + TikTok (photo post; tiktokData.title = first caption line). Stories: Instagram only.
