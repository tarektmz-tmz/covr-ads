# Guide-line + hook tests (Tarek 21 Dec 2026)
Mechanism: test many, measure weekly, the winner gets 2-3 reels next week, the other reels keep testing new lines. Repeat forever; a new line that beats the winner becomes the winner.

## How each reel is measured (Instagram API limits: no per-reel bio-link clicks)
- CLICK INTENT (main score): every guide line ends with a comment keyword, e.g. "Comment GUIDE". Count comments with that keyword per reel (Windsor comment_text). Score = keyword comments / 1,000 reach.
- SITE VISITS: Shopify sessions on /pages/rolex-buying-guide per day (ShopifyQL), matched to the reel posted that day.
- HOOK: views, reach, skip rate (first 3 s), average watch time (Windsor media_reel_skip_rate, media_reel_avg_watch_time).
- Log every reel below: date, media id, hook, guide line (ID), keyword, reach, keyword comments, score, guide-page sessions.

## Guide-line bank (spoken last, on-screen end card, caption line). Never a price unless Tarek gives one.
G1 Money list: "I put every Rolex that makes money, and every one that loses it, in my Rolex Buying Guide. Comment GUIDE and I'll send it."
G2 Dealer mindset: "Stop buying like a customer. Start buying like a dealer. Comment DEALER for my Rolex Buying Guide."
G3 Insider: "I spent years inside Rolex. Everything I learned is in my Rolex Buying Guide. Comment ROLEX."
G4 Full list: "That was 5. The full list is in my Rolex Buying Guide. Comment LIST."
G5 Fear of loss: "Before you lose money on your next Rolex, read my Rolex Buying Guide. Comment GUIDE."
G6 Topic match (use the guide chapter): "The full list of Rolex that hold value like a rock is in my Rolex Buying Guide. Comment ROCK."
G7 Question: "Want to know which Rolex to buy next? It's in my Rolex Buying Guide. Comment NEXT."
G8 Short: "Rolex Buying Guide. Link in bio." (control, no keyword: compare via site visits)

## Hook styles to rotate (first line, said in the first 2 seconds)
H1 Money loss: "You lose money the second you buy these Rolex."
H2 Money gain: "These Rolex make you money."
H3 Ranking: "Ranking every Rolex from impossible to easy."
H4 Insider: "As a former Rolex employee, here's what the boutique won't tell you."
H5 Number list: "5 Rolex you should never buy at retail."
H6 Mistake: "The Rolex mistake that costs buyers thousands."

## Week 1 plan (from 22 Dec)
Every reel gets a different guide line G1-G7 (one each). Sunday 27 Dec: score them, the winner goes on 2-3 reels in week 2, the rest test G8 + new lines.

## Results log
| Date | Media id | Column | Hook | Guide line | Keyword | Reach | Keyword comments | Score /1K | Guide sessions |
|---|---|---|---|---|---|---|---|---|---|
| 24 Dec | 17986666092138785 | Guide launch reel (outside grid) | Is that Rolex a good buy? | "Comment GUIDE and we'll send you the link" | GUIDE | to fill Sunday | 43 leads by 26 Dec 11:00 Dubai, all answered publicly | to fill | to fill |
| 26 Dec | 18069667826634138 | 5 Rolex never buy at retail (outside grid) | 5 Rolex you should never buy at retail | "Comment GUIDE and we'll send you the link" | GUIDE | to fill Sunday | 10 in the first 75 min (by 26 Dec 11:00 Dubai), auto-answered | to fill | to fill |
