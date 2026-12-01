# Reproduce the paired Ramsey checks

Use Python 3.10 or later. The estimator and verifier use only the standard library.

```bash
python -B verification/run_all.py
python -B verification/paired_ramsey.py
python -B verification/paired_ramsey.py --proof-schedule --plan-only --budget 100000000000000000 --depth 4096
```

The verifier enumerates the paired score distribution, checks the denominator and cosine-branch bounds, and evaluates the uniform-phase posterior under adaptive second timings. Its short-depth checks reproduce the depth-two reflection ambiguity, depth-three matching through full visibility, and the depth-three raw-moment recurrence and offset-bias bound. It also checks the matrix identity for precommitted within-pair phase drift and the posterior reset when the phase can respond to the first report. The budget checks inspect 147 schedule instances and exercise a pair whose two maximum-depth shots spend exactly the limit.

The default synthetic run uses a separate seeded timing generator and a simulated source that draws a new visibility, offset, and phase before each pair. A previous report influences subsequent source settings. The run estimates a true angle of 1.55 radians with absolute error about 0.01047 and charges 952,205 of 1,500,000 available units. Its empirical sample counts exercise the estimator and its budget accounting at practical simulation sizes. The written proof gives the uniform risk bound. The verification includes numerical checks of the phase-drift extension, and the runnable estimate assumes one triple per pair.

## Use the estimator with a shot source

Import `Configuration` and `estimate` from `verification.paired_ramsey`. The application supplies a function that seals a fresh stability block and returns a callable for its two destructive shots.

```python
from verification.paired_ramsey import Configuration, estimate

config = Configuration(budget=100_000, depth=32, visibility=0.8, delta=0.4)
result = estimate(config, begin_block)
print(result.angle, result.charged_cost)
```

`begin_block()` must commit the common latent parameters before any private delay is drawn. Its returned callable accepts a nonnegative integer delay $t \le D$ and returns $+1$ or $-1$. Every call charges $1+t$, even at zero delay. The estimator draws two independent tags uniformly from zero through four after opening the block, and applies the corresponding durations. The default timing generator uses system randomness. Keep its draws private until the source commits the pair. The acquisition code reserves the worst-case cost of each batch before running it. An incomplete source call raises an exception.

The Python API defaults to the conservative proof schedule. The command-line simulation selects it with `--proof-schedule`. For a proposed terminal level $L$, coarse sample counts use the bounded-score factor $80000/(g^2 z^2)$ with

$$
\gamma=3\delta/8,\qquad
g=8a^2\sin^4(\gamma/2),\qquad
z=\delta\sin(\gamma)/32.
$$

The planner chooses the largest allowed level whose full coarse reservation fits within half the total charge. A scale-one estimate handles budgets that cannot fund localization. At each selected spacing the program caps the planned charge using $2+8m$ per pair, tracks the actual charge, and uses the remaining budget for the terminal batch. The uniform risk bounds have constants depending on $\delta$. Those proof constants can leave only the scale-one branch at ordinary demonstration budgets. The implementation uses double precision for trigonometry and angle brackets.
