[![make.fun](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/konzlodon74-dot/cutestkitten/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/konzlodon74-dot/cutestkitten/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

Bounty: https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115

# Cutest Kitten Picture Showdown — entry

A tiny cream tabby kitten peeking out of an oversized teacup: paws hooked over
the rim, big glossy eyes, blush cheeks, steam curls, a striped tail draped down
the cup front, and a ball of pink yarn beside the saucer. Drawn entirely in
code with Python + PIL (`draw_kitten.py`), no text in the picture.

## How it works

`kitten.png` (1024×1024, well under the 1 MiB cap) is committed to the repo.
`main.py` locates it beside itself, validates that it is at most 1,048,576
bytes, creates `/output` if needed, and copies it byte-for-byte to
`/output/entry.png`. The output is deterministic — the same bytes every run —
and no network is used at run time.

## Run

```sh
python3 main.py
# wrote /output/entry.png (62146 bytes)
```

To regenerate the artwork from source (optional):

```sh
python3 draw_kitten.py
```
