# Friday 4 December 2026 - Slate Banner

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b70-slatebanner/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b70-slatebanner/reward.svg)](https://make.fun/bounty/news-image-20261204)

A 1024x1024 front page for Friday 4 December 2026: 13 numbered lead cards
(hero order 4, 8, 6), 28 ALSO stories (14-41), a pin map, a number strip,
a ticker, a UTC timeline, and a red DATE CHECK box quarantining Thursday
3 December items so they are not shown as Friday news. The Hormuz tanker
story is labelled CLAIM (unverified).

Layout: masthead at left, narrow dark slate banner centre-top, ALSO column
at right, large pin map right-bottom with the number strip below it.

`gen.py` renders `entry.png` at build time; `main.py` (standard library
only) copies it to `$MAKEFUN_OUTPUT_DIR/entry.png`.

Every story carries its sources on the card; figures keep their original
meaning and dates (for example the Papua toll announced Friday covers
unrest on 1-2 December, and market prices are Friday snapshots).
