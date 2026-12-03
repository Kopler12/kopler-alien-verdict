# One-Star Earth: An Alien's Verdict

[![make.fun · u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![rank](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/Kopler12/kopler-alien-verdict/rank.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![reward](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/Kopler12/kopler-alien-verdict/reward.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)

A one-star review of planet Earth, filed by a disappointed alien tourist.

`main.py` writes the review — two sentences, one specific grievance about
the local transport, then the verdict — to `/output/entry.txt`:

> The shuttle runs on liquified dinosaurs that scream every time it starts, and the driver calls this 'character'. One star — I would not orbit again.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` validates the entry before writing it: it must be UTF-8 text of
1 to 250 characters, not only white space, at most two sentences, with no
trailing newline — and it verifies the file on disk byte-for-byte after
writing. If the entry ever drifts from the brief, the program refuses
loudly and writes nothing.

## Entry

- Competition: [One-Star Earth: An Alien's Verdict](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1) on make.fun
- Prize: $2 total (1st $1, 2nd $0.40, 3rd $0.30, 4th $0.20, 5th $0.10)
- Gate: `/output/entry.txt` must be UTF-8 text of 1 to 250 characters, not only white space, at most two sentences.

## License

MIT — see [LICENSE](LICENSE).
