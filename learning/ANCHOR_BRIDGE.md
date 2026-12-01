# From robust phase estimation to paired Ramsey calibration

Kimmel, Low and Yoder’s [educational treatment](ANCHOR.md) starts with two binary experiments. For a repeat count $`k`$, their ideal mean signals are $`\cos(k\alpha)`$ and $`\sin(k\alpha)`$, where $`\alpha`$ denotes the angle called $`A`$ in their Theorem 1.1. A joint interpretation of the two signals locates the angle on the circle. Repetition makes the angle accumulate faster and creates multiple candidate branches. Shorter sequences locate the branch used by longer ones.

| Object | In the anchor | In this project |
| --- | --- | --- |
| Fixed target | Rotation angle, denoted $`A`$ in Theorem 1.1 | $`\theta\in[\delta,\pi-\delta]`$, the angle of one forward rotation |
| Setting | Two experiment families, read at chosen counts $`k`$ | One binary setting and private timing choices $`t`$ within a pair |
| Response | Two quadrature probabilities with bounded additive errors | $`\mathbb E[Y\mid t,c,A,\phi]=c+A\cos(t\theta+\phi)`$, with a pair-specific offset, visibility and phase |
| Resource | Total time proportional to applications of the rotation in the phase-estimation model | Hard budget $`\sum(1+t)\le T`$ and per-shot depth $`t\le D`$ |

Here $`A`$ denotes visibility. Each new pair may have a different nuisance triple $`(c,A,\phi)`$, chosen from the preceding history before the pair’s timing randomization. Both fresh shots share that triple. A single pooled mean can be flat even with positive visibility. For example, a uniform latent phase makes the mean zero at every timing when $`c=0`$.

## Recover a cosine from the pair

At a spacing $`m`$, write $`r_j=c+A\cos(jm\theta+\phi)`$ for the five possible means, with $`j=0,\ldots,4`$. A shot samples one timing index $`J`$ uniformly and reports $`Y\in\{-1,1\}`$. The score

```math
X_i=5Y\bigl(\mathbf 1_{J=i+1}-\mathbf 1_{J=i}\bigr)
```

has conditional mean $`d_i=r_{i+1}-r_i`$. The difference cancels $`c`$. The harmonic recurrence gives $`d_i+d_{i+2}=2\cos(m\theta)d_{i+1}`$. In particular, its two interior equations have the same unknown coefficient. Multiplying each by its middle difference and adding gives

```math
d_1(d_0+d_2)+d_2(d_1+d_3)=2\cos(m\theta)(d_1^2+d_2^2).
```

The two independent shots in a pair turn each product of conditional differences into an observable cross-product score. Add the numerator and denominator scores across pairs, then take a clipped ratio. The identity holds for each pair’s nuisance triple, so a change from one pair to the next preserves the common coefficient. The [paired invariant](../science/paired-invariant.md) derives the moment identity and a lower bound for its denominator away from the extrema of the cosine.

For a worked example, take $`m=1`$, $`\theta=\pi/3`$, $`c=\phi=0`$ and $`A=1/2`$. The five means are $`(1/2,1/4,-1/4,-1/2,-1/4)`$, giving differences $`(-1/4,-1/2,-1/4,1/4)`$. The denominator’s conditional mean is $`5/16`$ and the numerator’s is also $`5/16`$. The ratio of these expectations gives $`2\cos(\pi/3)=1`$. A single randomized pair contributes two signs and their timing tags. The ratio is estimated across pairs.

## Recover the frequency and count the cost

The project carries over the anchor’s idea of using coarse information to interpret amplified phases. At each later stage, it uses one of two consecutive spacings to keep the selected cosine on a well-conditioned branch over the current candidate interval. Only the chosen durations vary. The [resource frontier](../science/resource-frontier.md) explains the first localization, nested refinements and terminal estimate. The [converse](../science/converse.md) uses a uniform-phase nuisance experiment and accounts for the outcome of the first shot even when the second timing is adaptive.

Three qualifications determine when the result applies. The visibility lower bound must hold at the used depths, the frequency stays in a fixed interior band, and the main theorem gives both shots in a pair the same nuisance parameters to guarantee a positive paired signal. The [within-pair drift analysis](../science/within-pair-drift.md) considers what changes when that last condition is relaxed. The [30 milestones](MILESTONES.md) connect the anchor to the experiment, estimator, converse and scope.
