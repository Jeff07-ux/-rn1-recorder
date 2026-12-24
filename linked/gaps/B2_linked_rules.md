# B2 linked markets: written 24 December 2026, before any live price of a pair was looked at

## Hypothesis
If A can only happen when B happens, YES of A must not cost more than YES of B. When it does, YES on B plus NO on A pays at least $1.

## Pairs
Only markets of DIFFERENT Polymarket events (inside one event Polymarket already shows them together; the running gap bot watches those).
- deadline: same question, A has the earlier deadline
- level: same question and deadline, A has the harder number
- price: A = price reached (or closed above) inside a time window that lies completely inside the window of B, at the same or a harder level
- stage: A = later stage or better place of the same team in the same competition
For each A only the closest B of each kind of window is kept. Question words such as "next", "first", "most", "on" (a state on one day) are left out.

SAFE: the text check found no way for A = Yes and B = No (or a 50/50 result on one side only).
UNSURE: the logic holds, but the rules differ in source, wording, time zone, starting time, postponement date, or a 50/50 clause.
REJECT: the texts describe the event too differently, or A = Yes with B = No is clearly possible.
SAFE is a text check by a program. It is not a guarantee. The user checks these by hand.

## Gap
ask(YES B) + ask(NO A) + both fees < $1 for at least 5 shares on both sides (books walked level by level). ask(NO A) = 1 - bid(YES A), same book.
Fee per share = rate x p x (1 - p) with the rate each market shows. A gap starts when this becomes true and ends when it stops being true.
Books are used only while the connection is alive; a gap cut by a lost connection is marked and its length is a minimum.

## Reported
Number of gaps and of different pairs, length, profit at the full size available and at most $100 per gap, days until payout (end date of the later market),
return per year, and what is left when BOTH orders arrive 1, 5 or 30 seconds later at the prices then shown (0 if the gap is gone: no order is sent then).
The same pair counts as one independent case for the range, however often its gap returns.

## Verdict after 7 days, SAFE pairs only (UNSURE shown separately)
- REAL: at least 10 different pairs with a gap that is still there after 5 seconds, together at least $20 profit in the week after fees, the sum stays
  positive without the best 3 pairs, and the user has confirmed those pairs by hand.
- DEAD: less than $5 profit left after 1 second in the whole week.
- NOT PROVEN: everything else.

## Addition of 24 December 2026, 14:20 UTC, minutes after the recording began and before any verdict
- A gap that is open when the recording restarts (every 4 hours) or loses its line, and is open again within 10 minutes, is one gap. Its profit counts once.
- The profit in the verdict is the careful count: only the best gap of each pair, because one resting offer can flicker many times.
- Both changes make a REAL verdict harder, not easier.
- Known before this addition: the first minutes showed about 5 SAFE gaps, nearly all of the money in one pair (Bitcoin dip to $40,000).
