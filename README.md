# One Line: The Funniest Excuse for Being Late

[![make.fun · u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/ramadansyahp36-cell/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/ramadansyahp36-cell/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)

Entry for the [make.fun bounty "One Line: The Funniest Excuse for Being Late"](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64): a small Python program that writes one excuse line for being late.

## The line

> Sorry I'm late — my doorman wished me luck so sincerely that I went back upstairs to ask what he knew.

Sudden paranoia treated as a completely reasonable scheduling delay. One beat, punchline last, no setup.

## Run

```sh
python3 main.py /tmp/out/entry.txt
```

`main.py` checks the line against the bounty gate itself (UTF-8, 1–200 characters, not only whitespace, single line) plus on-task guards, writes it to `/output/entry.txt` (or the path given as `argv[1]`), reads it back and prints its sha256. Offline and deterministic: two runs write byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
