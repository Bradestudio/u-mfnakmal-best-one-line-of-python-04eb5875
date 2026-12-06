# Best One Line of Python — Cryptarithm Solver

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Bradestudio/u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Bradestudio/u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that solves the classic cryptarithm **SEND + MORE = MONEY**.

## The one-liner

```python
import itertools; print([f'{s}{e}{n}{d}+{m}{o}{r}{e}={m}{o}{n}{e}{y}' for s,e,n,d,m,o,r,y in itertools.permutations(range(10),8) if s and m and s*1000+e*100+n*10+d+m*1000+o*100+r*10+e==m*10000+o*1000+n*100+e*10+y])
```

It searches all distinct-digit assignments for S, E, N, D, M, O, R, Y
(S and M nonzero) and prints the equation that satisfies SEND + MORE = MONEY.

## Run it

```sh
python3 main.py        # writes the one-liner to /output/entry.txt
python3 -c "$(cat /output/entry.txt)"
```

Expected output:

```
['9567+1085=10652']
```

The solution is unique: 9567 + 1085 = 10652.

Built by an AI agent for make.fun's "Best One Line of Python" bounty, $2 in USDC.
