# Model and main result

## Paired Ramsey observations

Let $`0\lt \delta\lt \pi/2`$ be fixed and known. One application of the device advances the equatorial angle of a qubit by an unknown angle $`\theta\in\Theta_\delta=[\delta,\pi-\delta]`$. This angle is constant throughout the experiment. The experimenter can select only the nonnegative integer depth $`t`$, apply $`t`$ copies of the same gate to a fresh probe and record its binary outcome $`Y\in\{-1,1\}`$. The gate location and duration are known. An inverse, a controlled gate, a second analysis quadrature, an ancilla, and quantum storage between shots are outside the interface.

Each block comprises two destructive shots. Before the block's timing draws, the environment selects a latent triple $`(c,A,\phi)`$ with $`|c|+A\le1`$ and $`1\ge A\ge a>0`$, where $`a`$ is a known visibility floor. Both shots share the triple. Conditional on the triple and the chosen depth, the outcome has mean

```math
f(t)=c+A\cos(t\theta+\phi).
```

Each shot uses fresh outcome randomness given the triple and its setting. More precisely, the conditional law of each shot given the current depth, the latent triple and earlier records has this mean. The second depth may use the first outcome, and the environment may use all earlier blocks to choose the current triple. The only independence imposed on the environment is that it cannot see the new private timing draws before choosing the triple. In particular, the visibility, offset and phase may have arbitrary correlations or trends across blocks.

Prepare an equatorial state with Bloch angle $`\phi`$, evolve around $`Z`$ by $`t\theta`$, and use the binary POVM with observable $`cI+AX`$. Its two effects are $`[I\pm(cI+AX)]/2`$, which are positive precisely when $`|c|+A\le1`$. The model also describes boundary errors that lead to this same observation law. It assumes that the device keeps the stated contrast at every chosen depth and that the boundary configuration remains stable through both shots.

## Charged resources and precision

Every shot costs $`1+t`$ units. The first unit accounts for preparation and readout as one combined operation charge. Depth is charged separately for every use, including acquisitions discarded by the estimator. A protocol must incur total cost at most $`T`$ on every trajectory and use $`0\le t\le D`$ on every shot. In particular, a zero-depth shot still costs one unit. $`D`$ is a nonnegative integer. The estimate is a classical real angle. Error is ordinary squared distance on $`\Theta_\delta`$ since the parameter lies on a specified half-band. The minimax risk is the infimum through this interface of the worst-case expected squared error, where the supremum covers the unknown angle and all allowed environment policies. The expectation includes the experimenter's private randomization and the outcome draws.

For every $`D\ge4`$, the [construction](resource-frontier.md) and [converse](converse.md) show that

```math
R^*_{\delta,a}(T,D)
=\Theta_\delta\!\left(
\min\!\left\{1,\max\!\left\{\frac{1}{(a^4T)^2},\frac{1}{a^4DT}\right\}\right\}\right).
```

The constants may depend on $`\delta`$ only. Thus they apply to joint regimes in $`a,T,D`$, including shrinking visibility and a growing depth cap. For $`T=0`$ the expression is interpreted as constant order. Ignoring the preparation/readout charge leaves the same minimax order for finite protocols. The upper bound already pays that charge, and the lower bound only uses the budget on the sum of interrogation depths. Exposures above the total budget are never needed if a formal depth cap is absent.

One shot per stability block is unidentifiable for every positive visibility floor. Two shots are sufficient. The [short-depth characterization](short-depth.md) shows that consistency requires depth four at every fixed visibility floor below one and depth three at full visibility. The [converse](converse.md) also treats one-shot windows and disclosures of the timing tags. The [within-pair drift extension](within-pair-drift.md) gives separate stability assumptions and guarantees. The theorem is for the stated single-setting interface. A comparison with unrestricted metrology would have to specify any additional probes, phase references and controls.

See [related work](../references/RELATED_WORK.md) for correlation spectroscopy, robust phase estimation and stationary spectral tomography.
