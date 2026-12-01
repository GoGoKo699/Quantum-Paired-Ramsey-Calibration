# A hard-budget acquisition schedule

The [paired cosine estimator](paired-invariant.md) localizes the angle when the spacing is large and the current interval sits on one monotone branch. This page chooses spacings and sample counts that work globally and respect every realization of the budget.

## Spacings and nested intervals

At level $`0`$, use $`m=1`$ on the original interval $`I_{-1}=\Theta_\delta`$. At any later level $`i\ge1`$, use one of $`q_i=2^i`$ and $`q_i+1`$. Let $`x`$ be the midpoint of the current interval and choose the spacing whose phase $`mx`$ is farther from $`\pi\mathbb Z`$. The two phase values differ by $`x`$, which has distance at least $`\delta`$ from $`\pi\mathbb Z`$. By the triangle inequality on the circle with period $`\pi`$, one candidate has distance at least $`\delta/2`$.

After any nonterminal level $`i`$, intersect the current interval with the closed interval of radius

```math
r_i=\frac{\delta}{32\,2^i}
```

centered at that level's clipped estimate. The intersection contains the estimate and is never empty. Its radius is at most $`r_i`$. At the next level the selected spacing times the radius is at most $`3\delta/32`$, since $`(2^i+1)r_{i-1}\le3\delta/32`$ for $`i\ge1`$. Therefore each angle in the current interval has amplified angle at distance at least $`\gamma=\delta/4`$ from $`\pi\mathbb Z`$. The initial spacing $`m=1`$ already has this property on the full band. Whenever the new estimate lies within $`r_i`$ of the true angle and the old interval contained it, the new interval contains it as well.

The timing schedule can be set before data collection. At each positive level allocate equally sized, chronologically separate groups to both candidate spacings. Process the levels in order and select which group to use as a function of the records from earlier levels only. At each level the selected group can be fixed before either group begins, so conditional concentration applies even when the unused group precedes the selected group. The estimator need not change the acquisition schedule in response to any readout. The private setting within each block still uses fresh randomness.

## Allocation under the two caps

Choose $`\eta_\delta>0`$ sufficiently small, as specified below. If $`\eta_\delta a^4T\lt 1`$, return the midpoint of $`\Theta_\delta`$ without spending queries. In this regime the target risk in the [main result](model.md#charged-resources-and-precision) is bounded below by a positive $`\delta`$-dependent constant. Otherwise choose the largest level $`L\ge0`$ with $`M=2^L\le\eta_\delta a^4T`$ such that the two spacings are feasible. Level zero is feasible for $`D\ge4`$ and uses one spacing. At levels $`L\ge1`$, feasibility means $`4(2^L+1)\le D`$. This choice gives

```math
M=\Theta_\delta(\min\{D,a^4T\}),\qquad \lambda=\frac{a^4T}{M}\ge\frac{1}{\eta_\delta}.
```

Indeed, failure to double $`M`$ means that $`2M>\eta_\delta a^4T`$ or that $`D\lt 4(2M+1)\le12M`$. The upper comparison follows from the feasibility and budget inequalities.

For each nonterminal level $`0\le i\lt L`$, allocate to each spacing

```math
N_i=\left\lceil K_\delta a^{-4}\bigl[(L-i)+\log\lambda\bigr]\right\rceil
```

pairs. Allocate $`N_{\mathrm{fin}}=\lfloor T/(80M)\rfloor`$ pairs to each terminal spacing and output its clipped estimate without another update. A pair at spacing $`m`$ costs at most $`2+8m\le10m`$. At each level two groups together cost at most $`40\cdot2^iN_i`$, including the unused group. The preliminary levels thus cost at most

```math
C_\delta a^{-4} M(1+\log\lambda),
```

using $`\sum_{j\ge1} 2^{-j}j=2`$ and $`\sum_{j\ge1}2^{-j}=1`$ to sum the ceiling-inclusive bound. Once $`K_\delta`$ is fixed, choose $`\eta_\delta\le1/160`$ so small that $`C_\delta(1+\log x)/x\le1/2`$ for every $`x\ge1/\eta_\delta`$. Then the preliminary allocation costs at most $`T/2`$. The terminal groups cost at most $`T/2`$ by construction. Also $`T/(80M)\ge2`$, so $`N_{\mathrm{fin}}\ge T/(160M)`$. The schedule therefore has a deterministic cost ceiling even though the sampled interrogation lengths are random.

## Risk accounting across scales

Conditional on the truth belonging to the interval before a nonterminal level, the [one-scale tail](paired-invariant.md#finite-sample-bound) at threshold $`u=r_i`$ bounds the probability of its first exclusion. Since $`m r_i\ge\delta/32`$, choosing $`K_\delta`$ large enough yields the bound

```math
p_i=\lambda^{-1}2^{-3(L-i)}.
```

If the first exclusion occurs at level $`i`$, every subsequent estimate still belongs to $`I_{i-1}`$, as does the truth. The squared error is at most $`C_\delta 2^{-2i}`$, with the same form at $`i=0`$ by the bounded total band. Summing over first exclusions costs at most

```math
C_\delta\sum_{i\lt L}2^{-2i}\lambda^{-1}2^{-3(L-i)}
\ \le\ \frac{C_\delta}{\lambda M^2}.
```

This allocation makes mistakes at coarse levels rarer, where an error would have greater cost. A uniform failure probability across levels would give a weaker bound. If there is no preliminary exclusion, condition on the history entering the terminal level and apply the one-scale squared-risk bound. Since $`m\ge M`$, that part contributes at most

```math
\frac{C_\delta}{N_{\mathrm{fin}} a^4M^2}
\ \le\ \frac{C_\delta}{a^4TM}.
```

The two terms match because $`\lambda M^2=a^4TM`$. Substituting the value of $`M`$ proves the [upper bound](model.md#charged-resources-and-precision). The proof charges all shots and needs only classical storage and arithmetic. It inherits multiscale phase localization from robust phase estimation and obtains its per-scale observation from a different, paired experiment. See [related work](../references/RELATED_WORK.md).
