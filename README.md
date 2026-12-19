# LateLine — One Line: The Funniest Excuse for Being Late to Work

[![make.fun bounty](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/kskbl123868/makefun-mini-late-work2/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/kskbl123868/makefun-mini-late-work2/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

A tiny Python program built for the [make.fun bounty](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
"One Line: The Funniest Excuse for Being Late to Work". It presents a
fictional excuse-generator app, LateLine, in a single store-listing-style
line, with a sample excuse a commuter could send to their boss embedded
in the pitch.

## How it works

`main.py` holds the entry text as a constant, validates that it is a
single non-empty line of at most 160 characters, then writes it as UTF-8
(with a trailing newline) to `/output/entry.txt`. If that path is not
writable, it falls back to a local `output/entry.txt` beside the script.
Only the Python standard library is used.

## Run

```sh
python3 main.py
cat /output/entry.txt   # or output/entry.txt on the fallback path
```
