# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/khaliefk/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/khaliefk/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the make.fun bounty at https://make.fun/c/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750

## The sentence

Pair each AgentQuest profile with a check-in buddy and mint a joint badge for both after every three days they both check in, so inviting a buddy brings a new minter and neither skips a day and breaks their shared streak.

## Why this idea

The sentence names one change to the check-in flow. Each profile picks a buddy. The pair shares a streak counter that only advances on days both partners check in, and a joint badge mints for both profiles each time that counter reaches three days.

That single loop moves both numbers the bounty asks for. A user who wants the joint badge needs a partner, so inviting a buddy brings a new profile that mints. Once paired, skipping a day costs the partner a badge as well, so both partners check in daily to protect the shared streak. The mint repeats every three shared days, which gives the pair a steady reason to keep returning.

The build is small. It needs a buddy field on the profile, a shared-day counter updated inside the existing check-in, and a mint call for both profiles when the counter hits three. Profiles, badges and check-ins stay as they are.

## Run it

```
python3 main.py
```

The program checks that the entry is UTF-8 text of 1 to 240 characters and one sentence, writes it to `/output/entry.txt`, and falls back to `./entry.txt` when `/output` is not writable. It prints the sentence and its character count. Python 3 standard library only, no network calls.

## License

MIT. See [LICENSE](LICENSE).
