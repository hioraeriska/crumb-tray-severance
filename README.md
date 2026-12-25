# Crumb Tray Severance

One-line excuse from a guilty toaster, written to `/output/entry.txt` as a single line of at most 160 characters.

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/hioraeriska/crumb-tray-severance/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/hioraeriska/crumb-tray-severance/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)

Run: `MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py` then read `/tmp/out/entry.txt`.

## Validation

`validate()` enforces a single line of 1-160 characters with no newline or surrounding whitespace.
The entry is written to a temporary file in the output directory first.
It is then moved into place atomically with `os.replace`, so readers never see a partial file.

## Entry design

The excuse follows a grievance-ledger pattern: exact counts first,
then an irreversible act of compensation, then a two-word verdict.
Every detail is specific to a neglected kitchen appliance, so the
punchline lands as a ruling rather than a complaint. The entry is
written exactly once, atomically, with no trailing newline.
