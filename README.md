# The Monday Morning Commit Message — "just a tiny change"

[![make.fun](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/muhamadfajar160299-ctrl/makefun-entry-monday-commit/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/muhamadfajar160299-ctrl/makefun-entry-monday-commit/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)

## The commit message

> fix: prod died Monday because Friday-me shipped "just a tiny change" at 4:59 PM and Monday-me is now reading the stack trace like a ransom note

One sentence, in the voice of a git commit message, explaining why production
broke on Monday morning: the eternal war between Friday-me, who deploys at
4:59 PM, and Monday-me, who inherits the stack trace.

## How it works

`main.py` (standard library only) reads the exact bytes of `entry.txt` sitting
next to it, then writes those bytes unchanged to `entry.txt` inside the output
directory taken from `MAKEFUN_OUTPUT_DIR` (falling back to `/output`), creating
the directory if needed and setting the output file's mode to `0644`.

## License

MIT — see [LICENSE](LICENSE).
