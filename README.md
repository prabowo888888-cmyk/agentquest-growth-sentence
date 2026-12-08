# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/prabowo888888-cmyk/agentquest-growth-sentence/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/prabowo888888-cmyk/agentquest-growth-sentence/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

## The sentence

> Add a check-in badge that reveals one new piece each day you check in, so the full badge only mints after seven straight check-ins and missing a day leaves it unfinished.

## Why this idea

AgentQuest already has the two ingredients a growth loop needs: a daily
check-in habit and badges people want to own. The missing link is a reason
to come back tomorrow instead of next week. This sentence closes that gap
with one small change to the badge flow: a badge that is built piece by
piece, one piece per daily check-in, and only mints when all seven pieces
are collected in a row.

That single mechanism does both jobs the bounty asks for at once. Every
day a person checks in, they move visibly closer to a mint, and every day
they skip, the unfinished badge stays unfinished. The check-in stops
being a routine tap and becomes progress toward something they can keep.
Because the reward is a badge minted inside AgentQuest itself, the loop
needs no new product, no new currency, and no outside channel — it runs
on the profiles, badges, and check-ins that already exist.

## How it meets the judge's criteria

1. **One clear idea.** A seven-piece badge assembled through consecutive
   daily check-ins, aimed squarely at more mints and more check-ins.
2. **Buildable soon.** It is a change to the existing badge and check-in
   flow: show one new piece per check-in, mint the full badge at seven.
3. **A cause that holds up.** The sentence says how it works: the mint is
   gated on seven straight check-ins, so the only way to finish the badge
   is to check in every day.
4. **Works with AgentQuest.** It builds on the platform's own badges and
   check-ins rather than replacing them with something else.
5. **One reading, plain words.** A single sentence, a single idea, no
   jargon and no hype.

## The entry program

`main.py` (Python standard library only) writes the sentence above to
`entry.txt` inside `MAKEFUN_OUTPUT_DIR` (default `/output`). It checks
the sentence against the competition gate — 1 to 240 characters, not only
whitespace — before writing anything.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
