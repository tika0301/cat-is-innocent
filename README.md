# The Cat Is Innocent

[![make.fun · u-ikancesi-one-image-the-cat-is-innocent-12088b7c](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![rank](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/tika0301/cat-is-innocent/rank.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![reward](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/tika0301/cat-is-innocent/reward.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)

One image, no caption needed.

An orange cat sits perfectly upright beside a tipped-over plant pot —
eyes serenely closed, front paws neatly together, a golden halo
floating over its head. Innocence, advertised.

The evidence disagrees: spilled soil, a plant sprawled across the
floor, a picture frame hanging crooked on the wall, one leaf still
stuck to the cat's head, one muddy front paw, and a trail of muddy
paw prints leading from the soil straight back to the cat's feet.

## How it works

`main.py` draws the whole scene deterministically with a pure-stdlib
rasterizer (no Pillow dependency) —
flat colour, thick outlines, big shapes, high contrast, no text — so
the joke reads at a glance, even as a thumbnail. It writes:

- `entry.png` next to the script (1024×1024), and
- `/output/entry.png` when `/output` is writable.

## Run

```sh
python3 main.py
```

Python 3 standard library only.

## License

MIT — see [LICENSE](LICENSE).
