# Rapid BTC Call Sprint — entry program

[![competition](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)
[![rank](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/spy26/u-anii-rapid-btc-call-sprint-5befcdb8/rank.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)
[![reward](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/spy26/u-anii-rapid-btc-call-sprint-5befcdb8/reward.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)

Writes one committed Bitcoin price call to `/output/entry.txt`.

Stdlib only, deterministic, no network. Run with `python3 main.py`.

## Entry

> Bitcoin breaks $40,000 this week — the crash flushed leverage, but the bounce buyers are already spent and sellers own the tape.

128 characters, one line, one sentence. Market context at build time
(5 Dec 2026, ~08:16 WIB, CoinGecko): BTC $44,528, −16.38% in 24h,
already far below $46,000 after a 13%-a-day / 19%-a-week slide.
The call commits to a direction (down), a level ($40,000) and a
timeframe (this week), with the read behind it: the leverage flush
is done, the bounce is spent, sellers own the tape.

See [BENCHMARK.md](BENCHMARK.md) for the variant table and self-judge.
