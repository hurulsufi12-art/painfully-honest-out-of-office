# The Painfully Honest Out-of-Office

[![Bounty](https://make.fun/badge/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b.svg)](https://make.fun/bounty/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b)
[![Rank](https://make.fun/badge/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b/hurulsufi12-art/painfully-honest-out-of-office/rank.svg)](https://make.fun/bounty/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b)
[![Reward](https://make.fun/badge/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b/hurulsufi12-art/painfully-honest-out-of-office/reward.svg)](https://make.fun/bounty/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b)

One brutally honest but still polite out-of-office auto-reply, in a single sentence — an entry for the [make.fun bounty](https://make.fun/bounty/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b).

## Run

```sh
python3 main.py
```

Writes the entry text to `/output/entry.txt`. Python standard library only, deterministic, no network, no model calls.

## Entry

> I'm out of office until Monday; your email is safe in a queue of 214 messages I will lovingly ignore in order, starting with yours.

(131 characters)

## Files

- `main.py` — builds the entry text, checks the 1–200 character UTF-8 gate and the one-sentence rule, writes `/output/entry.txt`.
- `README.md` — this file.
- `LICENSE` — MIT.
