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

G9 WINNER week 1 (Tarek's own line): "Want to know which Rolex make you money and which cost you money? Comment GUIDE and we'll send you the link."
G10 Before you pay: "Know before you pay: what to buy, what to skip. Comment GUIDE and I'll send you the link."
G11 One word: "Comment GUIDE. I'll send you my Rolex Buying Guide."
G12 Your watch: "Not sure about the Rolex you were offered? Comment CHECK."

## Hook styles to rotate (first line, said in the first 2 seconds)
H1 Money loss: "You lose money the second you buy these Rolex."
H2 Money gain: "These Rolex make you money."
H3 Ranking: "Ranking every Rolex from impossible to easy."
H4 Insider: "As a former Rolex employee, here's what the boutique won't tell you."
H5 Number list: "5 Rolex you should never buy at retail."
H6 Mistake: "The Rolex mistake that costs buyers thousands."

H7 WINNER week 1, secret place: "The one Rolex counter where the waiting list doesn't work."
H8 Offered: "Offered this Rolex? Read this before you say yes."
H9 Contrast: "Same Rolex, wrong dial. Thousands less."

## Week 1 plan (from 22 Dec)
Every reel gets a different guide line G1-G7 (one each). Sunday 27 Dec: score them, the winner goes on 2-3 reels in week 2, the rest test G8 + new lines.

## Results log
| Date | Media id | Column | Hook | Guide line | Keyword | Reach | Keyword comments | Score /1K | Guide sessions |
|---|---|---|---|---|---|---|---|---|---|
| 22 Dec | 17919256743581193 | Face: airport remake | The one Rolex counter where the waiting list doesn't work | none in caption | - | 67,121 | 0 | - | 0 (9 on 23 Dec) |
| 22 Dec | 18107566319382514 | Knowledge: Saros | It knows November has 30 days | none | - | 5,431 | 0 | - | 0 |
| 24 Dec | 18186954199439489 | Face: top 5 first Rolex remake | Buying your first Rolex? | G7 | NEXT | 17,658 | 0 | 0.0 | 31 (shared with the launch reel) |
| 24 Dec | 17986666092138785 | Guide launch reel (outside grid) | Is that Rolex a good buy? | "Comment GUIDE and we'll send you the link" | GUIDE | 3,989 | 48 people | 12.0 | 31 |
| 25 Dec | 17869197522693311 | Guide: Navigator (outside grid) | If you could see the future like the Navigator | "Comment ROLEX and we'll send you the link" | ROLEX | 1,493 | 1 | 0.7 | 9 |
| 26 Dec | 18069667826634138 | 5 Rolex never buy at retail (outside grid) | 5 Rolex you should never buy at retail | G9 | GUIDE | 19,657 | 55 people | 2.8 | 53 |

## Week 1 result (27 Dec, 09:50 Dubai)
- Winning guide line: G9, keyword GUIDE (101 different people on 2 reels). NEXT = 0, ROLEX = 1. The launch reel is an ad for the guide, so its score is not comparable with a normal reel.
- Winning hook: H7 airport (84,313 views, 43% skip). H5 never-buy list: 25,244 views in 24 h, longest watch time (23 s).
- Views at that moment: Face 84.3K / 20.4K; Knowledge 6.1K; Availability 2.1K, 1.9K, 0.9K (Patek 5168G lowest).
- Followers: +310 on 20-25 Dec vs +165 on 14-19 Dec; 9,703 total.
## Week 2 plan
- G9 (GUIDE) on: remake_pepsi_bezel (29 Dec), remake_dont_just_make_money (30 Dec, G1 = same keyword), datejust_box_papers (1 Jan). Others test: G4 27 Dec, G2 28 Dec, G3 31 Dec, G10 Sky-Dweller bezel.
- Hooks H7 and H5 go on the two double-down reels (airport_part2, never_buy_retail_part2); finished reels can't get a new spoken hook without credits.

## GUIDE count, 27 Dec 15:45 Dubai (different people)
- 17986666092138785: 48
- 18069667826634138: 60
- 18127160881945367: 35
- 18127160881945367 = 6 Rolex lost their value (posted 27 Dec 11:52, hook: 6 Rolex lost their value, guide line G9)

## GUIDE count, 28 Dec 12:25 Dubai (different people)
- 18127160881945367: 97
- 18069667826634138: 62
- 17986666092138785: 56
- 18043744520894448: 3
- 18043744520894448 = 5 Rolex always going up (posted 28 Dec 08:42, guide line G9)

## GUIDE count, 29 Dec 12:25 Dubai (different people)
- 18127160881945367: 106
- 18069667826634138: 64
- 17986666092138785: 61
- 18043744520894448: 17
