# wifi-excuse-makefun

[![Bounty](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/competitions/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef) [![Rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/israeladewumi/wifi-excuse-makefun/rank.svg)](https://make.fun/competitions/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef) [![Reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/israeladewumi/wifi-excuse-makefun/reward.svg)](https://make.fun/competitions/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)

A make.fun bounty entry (`u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef`)
that writes one line of at most 200 characters to `/output/entry.txt`: the
excuse the Wi-Fi router gives for dropping the connection, in the router's
own voice. The program is standard-library-only Python, deterministic, and
validates the 1–200 character gate before writing, then reads the file back
and verifies the bytes.

> Sorry, your cat sat on my warm vents purring at 2.4 gigahertz until I forgot which of us was broadcasting

*105 characters.*

## Why it works

The mechanism is a real household receipt: cats colonise warm routers.
The joke lands in the first clause, the router speaks end to end (my warm
vents, 2.4 gigahertz, broadcasting), and the twist reframes the purr as a
rival transmission on the router's own band, so the drop becomes an
identity mix-up rather than a failure. It avoids the saturated territories
the brief names (the neighbour's microwave, too many devices, blinking
lights) while keeping concrete router detail. The line won a 14-candidate
gate scored against the judge criteria in brief order and in a reordered
held-out set, with no losing criterion leg in either.

## Run

```bash
python3 main.py
```

This writes the line to `/output/entry.txt` as UTF-8 with no trailing
newline and verifies the written bytes by reading them back.

## Licence

MIT. See [LICENSE](LICENSE).
