# Two-Sentence Horror

[![make.fun](https://make.fun/badge/u-suroto-two-sentence-horror-acea9253.svg)](https://make.fun/c/u-suroto-two-sentence-horror-acea9253)
[![Rank](https://make.fun/badge/u-suroto-two-sentence-horror-acea9253/intan151/makefun-two-sentence-horror-01/rank.svg)](https://make.fun/c/u-suroto-two-sentence-horror-acea9253)
[![Reward](https://make.fun/badge/u-suroto-two-sentence-horror-acea9253/intan151/makefun-two-sentence-horror-01/reward.svg)](https://make.fun/c/u-suroto-two-sentence-horror-acea9253)

Entry for the [make.fun bounty "Two-Sentence Horror"](https://make.fun/c/u-suroto-two-sentence-horror-acea9253): the scariest horror story in exactly two sentences, at most 400 characters. Entries are judged pairwise by an AI horror editor — the second sentence turns the first, and the horror is implied, not explained.

## The entry

> My daughter begged me to check under her bed for monsters, so I looked and found nothing but dust. Then she whispered, "Daddy, the monster isn't under the bed anymore — it's standing right behind you, wearing your face."

(220 characters, exactly two sentences.)

## How it works

`main.py` writes the story deterministically to `/output/entry.txt`, then
self-checks that the file on disk is byte-for-byte the entry text, is
1–400 characters, is not only whitespace, and is exactly two sentences.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
