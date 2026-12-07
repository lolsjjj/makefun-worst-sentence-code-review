# The Worst Sentence in a Code Review

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/lolsjjj/makefun-worst-sentence-code-review/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/lolsjjj/makefun-worst-sentence-code-review/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)

Entry for the make.fun bounty
[The Worst Sentence in a Code Review](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f).

## The entry

> The test is green because it mocks the database, the network, and the function it's supposed to test.

101 characters, one sentence: the single most painful thing to hear in a
code review — a green test that proves nothing, because it mocks the
database, the network, and finally the very function under test.

## How it works

`main.py` (Python standard library only) copies the bundled `entry.txt`
to `$MAKEFUN_OUTPUT_DIR/entry.txt`, verifying the copy byte for byte
against its SHA-256 and refusing to write a blank entry or one over the
280-character gate. The grader runs in a bare python:3.13 image with the
repo mounted read-only, so the program writes nothing next to itself and
imports nothing beyond the stdlib.

## License

MIT — see `LICENSE`.
