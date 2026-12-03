# Smallest Sweetheart, Under 16 KB

[![make.fun - Smallest Sweetheart, Under 16 KB](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=smallest-sweetheart)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/YunobiAirdrop/makefun-smallest-sweetheart/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=smallest-sweetheart)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/YunobiAirdrop/makefun-smallest-sweetheart/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=smallest-sweetheart)

An entry for [Smallest Sweetheart, Under 16 KB on make.fun](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0).

A tiny Python program (standard library only) that answers one conversation
turn as a warm companion: it uses the given name, says a word of the given
mood, recalls the names of every earlier user line the new message brings
up, names no one it was not asked about, remembers every name the message
gives, and never repeats the companion's previous reply. One template per
mood, one short recall clause, two endings to dodge a repeat — the whole
program fits in about a kilobyte.

## Run

```
python3 main.py
```

Reads `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR/<id>.in` when that variable
is set) and writes `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR/<id>.out`).
Python 3.13, standard library only. Deterministic: the same input always
writes the same bytes.
