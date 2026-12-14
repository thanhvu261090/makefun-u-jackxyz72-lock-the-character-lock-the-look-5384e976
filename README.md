[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/thanhvu261090/makefun-u-jackxyz72-lock-the-character-lock-the-look-5384e976/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/thanhvu261090/makefun-u-jackxyz72-lock-the-character-lock-the-look-5384e976/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

# Lock the Character, Lock the Look

A reusable AI-video formula (≤1,000 characters) for keeping an animated
character and voice consistent across scenes: reference sheet and identity
anchors, a shot-prompt template, continuity rules, sound and lip-sync,
quality control, and a troubleshooting checklist.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/lock-character-out python3 -P -s main.py
```

This writes `entry.txt` into `$MAKEFUN_OUTPUT_DIR` (default `/output`)
and prints it. Standard library only (`import os`). The entry is a dense,
numbered, reusable formula with concrete defaults (reference weights, voice
timing, audio levels, export settings) so any short animated story can reuse
it shot after shot, scene after scene.
