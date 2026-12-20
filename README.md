# SnackHeistGuardDog

[![make.fun](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a.svg)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)
[![rank](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/nonicon/SnackHeistGuardDog/rank.svg)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)
[![reward](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/nonicon/SnackHeistGuardDog/reward.svg)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)

A wordless comedy image entry: the world's worst guard dog, beaming with
dopey pride under a tilted security cap, enthusiastically shines its
flashlight for a tiny raccoon raiding snacks from the kitchen counter
instead of guarding the house it was hired to protect.

## The gag

The dog is not failing at its job by accident — it is helping. Tail
wagging, tongue out, eyes blissfully shut, it spotlights the loot while
the raccoon, cheeks stuffed and paws full of cookies, sits beside a
bulging sack of donuts and cheese next to a tipped-over cookie jar. The
picture is completely wordless: no captions, speech bubbles, labels,
signage, or lettering anywhere, and both characters are original.

## How it runs

`main.py` is standard-library only and needs no network access. It copies
the shipped artwork (`assets/snack-heist.png`, 1024x1024, palette
optimized to stay well under the 1 MiB gate) to `entry.png` in the output
directory (`OUTPUT_DIR` if set, otherwise `/output`), clearing only the
output directory's contents, then verifies the PNG signature, IHDR
dimensions, and file size before reporting success.

```sh
python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
