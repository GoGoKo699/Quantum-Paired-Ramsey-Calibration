# Lower bounds and identifiability

## A least-favorable two-shot experiment

For each pair independently choose $`c=0`$, $`A=a`$ and a uniform $`\phi`$ on $`[0,2\pi)`$. This environment obeys the [model](model.md), so its risks lower-bound the worst-case risk. The first bit is fair. For fixed first depth $`t_1`$ and first bit $`y_1`$, the posterior density for $`\phi`$ is

```math
\frac{1+y_1a\cos(t_1\theta+\phi)}{2\pi}.
```

The experimenter may choose the second depth $`t_2`$ using $`y_1`$, earlier records and private randomization. Conditional on those observations and choices, the second mean is

```math
\mathbb E[Y_2\mid y_1,t_1,t_2]
=\frac{y_1a^2}{2}\cos((t_2-t_1)\theta).
```

This follows by integrating the product of the two cosines and using that their sum-phase term averages to zero. Hainzer and coauthors obtain the same cosine law for pair parity in simultaneous correlation spectroscopy with a shared random oscillator phase. Here the law is a hard subexperiment inside a larger class that allows arbitrary history-dependent offset, phase and visibility. See [related work](../references/RELATED_WORK.md).

## Hard time and depth bounds

Compare two frequencies in the band separated by $`\Delta>0`$. The conditional second-bit probabilities lie in $`[1/4,3/4]`$ for both, since $`a\le1`$. The binary relative entropy between them is at most a constant times the square of their difference in means. The cosine is 1-Lipschitz and bounded by one, so with $`\ell=|t_2-t_1|`$ the conditional divergence is at most

```math
C a^4\min\{\ell^2\Delta^2,1\}.
```

Include the experimenter's parameter-independent private random seed in the transcript. The timing decisions, first outcomes and optional stopping decisions have identical conditional kernels at any fixed history under the two parameters. They add zero divergence in the chain rule. The divergence of the full record, including the estimate if desired, is therefore bounded by the expected sum of the displayed per-block quantity. For each actual record, $`\ell\le D`$ and the sum of all $`\ell`$ is at most the sum of the depths and hence at most $`T`$. The inequalities $`\min\{x^2,1\}\le x`$ for $`x\ge0`$ and $`\ell^2\le D\ell`$ now imply

```math
D_{\rm KL}(P_\theta\|P_{\theta+\Delta})
\ \le\ C a^4T\min\{\Delta,D\Delta^2\}.
```

For the charged model there are at most $`\lfloor T\rfloor`$ shots, so the chain rule can be applied to a fixed-length transcript padded after stopping. The same argument applies for a finite gate-only protocol with zero-depth calls: the sum yields the identical bound on every transcript prefix, and the full-record bound follows by taking the supremum over the prefix sigma fields. Incomplete blocks contribute no divergence from their first bit.

Write $`W=\pi-2\delta`$ for the width of the band. Take

```math
\Delta=c_\delta\min\!\left\{1,\max\!\left\{
\frac{1}{a^4T},\frac{1}{\sqrt{a^4DT}}
\right\}\right\},
```

where $`c_\delta\le W/2`$ is small enough to bound the divergence by an absolute constant below $`1/2`$. If the first term inside the maximum dominates, $`a^4T\Delta\le c_\delta`$. If the second dominates, $`a^4DT\Delta^2\le c_\delta^2`$. Choose the two frequencies symmetrically about $`\pi/2`$. Any angle estimator induces a test by choosing its nearer frequency. A test mistake requires absolute error at least $`\Delta/2`$. The sum of the two testing errors is at least one minus total variation. Pinsker's inequality therefore gives worst-case squared risk at least a fixed multiple of $`\Delta^2`$. At $`T=0`$, use any two distinct fixed interior angles and the absence of observations. These bounds match the [schedule](resource-frontier.md).

## One-shot impossibility

If a stability block contains a single shot, draw a fresh uniform phase every block with $`A=a`$ and $`c=0`$. Every bit is then conditionally fair, at every chosen depth and every history. The full transcript law is identical at all frequencies. The argument proves unidentifiability even for maximal visibility. If only deterministic nuisance sequences are considered, the same minimax lower bound follows by averaging deterministic sequences drawn before the experiment.

## Why depth four is necessary at low visibility

Take any two distinct fixed frequencies close to $`\pi/2`$ within $`\Theta_\delta`$, so that $`\sin\theta\sin(\theta/2)\ge1/2`$ for both. At each frequency choose the same nuisance in every block using

```math
\phi=-\frac{3\theta}{2},\qquad
A=\frac{a}{\sin\theta\sin(\theta/2)},\qquad
c=-A\cos(3\theta/2).
```

For $`0\lt a\le1/4`$, these choices satisfy $`a\le A\le2a`$ and $`|c|+A\le4a\le1`$. At the four depths $`0,1,2,3`$ the means are exactly $`(0,2a,2a,0)`$, using $`\cos(\theta/2)-\cos(3\theta/2)=2\sin\theta\sin(\theta/2)`$. Fresh shot outcomes therefore give equal transcript laws at the two fixed frequencies for every protocol confined to these depths. Arbitrarily large total budget cannot distinguish them. Together with the upper bound at $`D=4`$, this establishes the minimum feasible depth in the stated visibility range.

## Why private timing matters

Suppose both timings $`t_1,t_2`$ are fixed and announced before the nuisance is chosen. If $`0\lt a\le1/2`$, the environment can take $`A=a`$, $`\phi=-\theta(t_1+t_2)/2`$ and $`c=-a\cos(\theta(t_1-t_2)/2)`$. Both means are zero and $`|c|+A\le1`$. This defeats all such announced pairs, even if their settings are scheduled using earlier blocks. This example concerns pairs whose two timings are revealed before either outcome. The constructed schedule can announce its group sizes and candidate spacings while still drawing each pair's two timing tags privately after its triple is fixed.
