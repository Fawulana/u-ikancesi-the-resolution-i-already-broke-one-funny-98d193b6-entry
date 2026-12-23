# The Resolution I Already Broke: One Funny Line

[![make.fun · u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6.svg)](https://make.fun/c/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)
[![rank](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/Fawulana/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6-entry/rank.svg)](https://make.fun/c/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)
[![reward](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/Fawulana/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6-entry/reward.svg)](https://make.fun/c/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)

A deterministic, offline, stdlib-only Python entry that prints one funny line about a resolution broken on January 1st and writes the same line to `entry.txt`. Fourteen alarms are set, every one is negotiated with, and noon still wins: undefeated.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

No network, no randomness, no dependencies: every run produces exactly the same single line. If the output directory is read-only, the program still prints the line and exits with code 0.
