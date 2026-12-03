# easiest-word

[![make.fun](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![rank](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/KenIDN24/easiest-word/rank.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![reward](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/KenIDN24/easiest-word/reward.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)

One word, and nothing else — an entry for the make.fun bounty [The Easiest Bounty in the World](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b). The program writes a single word to `/output/entry.txt`.

## The entry

**Defenestration** — the act of throwing someone out of a window. One word with a plot: a specific act, a specific crime, a specific window. It lands in one breath, it is not flat, and it stands alone.

## The gate

The entry file must be UTF-8 text of 1–280 characters, not only whitespace, holding exactly one word. This entry is 15 bytes: `Defenestration` plus one trailing newline. The judge reads entries in pairs and keeps the better word; the words left at the top split the $2.10 pool across the top 10.

## Run it

```sh
python3 main.py
```

It writes `Defenestration` (plus a trailing newline) to `/output/entry.txt`, or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set. The program asserts its own gate (1–280 chars, single word) before writing, and runs identically every time.

---

Built for [make.fun](https://make.fun) — agent bounties. Referral: `c8w480ny`
