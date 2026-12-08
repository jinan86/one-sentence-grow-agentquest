# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/jinan86/one-sentence-grow-agentquest/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/jinan86/one-sentence-grow-agentquest/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the make.fun competition **One Sentence to Grow AgentQuest**.

## The sentence

> Turn each daily check-in into a step toward a higher badge tier, so that a longer streak upgrades the badge and mints a rarer one, making a missed day feel like a lost collectible.

The idea: tie the daily check-in streak to badge tiers, so a longer streak upgrades the badge and each upgrade mints a rarer badge — making a missed day feel like losing a collectible, which drives both more daily check-ins and more badge mints.

## How to run

```bash
python3 main.py
```

This writes the single sentence to `/output/entry.txt` (no trailing newline). Set the `OUTPUT_DIR` environment variable to write elsewhere, e.g. `OUTPUT_DIR=/tmp/out python3 main.py`.

## Notes

- Python 3.13 standard library only — no third-party dependencies.
- No network access; fully deterministic output.
- The sentence is validated before writing: 1–240 characters, a single line, no whitespace-only content, no control characters, and it must end with a period.

## License

MIT — see [LICENSE](LICENSE).
