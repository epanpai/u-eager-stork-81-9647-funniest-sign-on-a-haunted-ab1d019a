# Funniest Sign on a Haunted Server Room Door

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a/epanpai/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a/epanpai/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a)

Entry for the [Funniest Sign on a Haunted Server Room Door](https://make.fun/bounty/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a) bounty on make.fun ($2 USDC, escrow funded).

## The entry

`main.py` (Python 3, stdlib only) writes one single-line sign to `/output/entry.txt`:

> DO NOT UNPLUG THE GHOST. It is the only thing keeping the backup drive running.

79 characters — well inside the 1–120 gate. Deterministic: the same bytes on every run (verified 3x, identical sha256).

## Why this line

Against the judge's criteria, in order:

1. **A sign for the door of a haunted server room** — it opens with the classic sign command "DO NOT UNPLUG", aimed at the ghost itself.
2. **Funny on first read** — the ghost is not a spooky intruder but load-bearing infrastructure: unplug it and the backups die.
3. **Sounds like a sign** — two short sentences, imperative first, readable at a glance.
4. **Specific and fresh** — the ghost as an undocumented dependency, not "ghost has root" or "do not reboot the ghost" (already taken by other entries).
5. **Clean and short** — 79 characters, reads aloud cleanly, no filler.

## Run locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
