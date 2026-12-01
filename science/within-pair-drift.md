# When the two Ramsey fringes differ

The [two-shot model](model.md) keeps one harmonic fringe fixed across both shots of a block. The recurrence also supports a larger class in which phase, offset and amplitude may differ. The timing of those changes matters. A phase difference fixed before either shot can approach a quarter cycle. A phase adjustment that reads the first report can erase the signal at much smaller angles.

## Two fringes fixed before the pair

Let the two shots have means $`f_\ell(t)=c_\ell+A_\ell\cos(t\theta+\phi_\ell)`$, $`\ell=1,2`$, with $`|c_\ell|+A_\ell\le1`$ and $`A_\ell\ge a`$. Both triples are chosen before the two private timing tags. They may depend on completed blocks. Conditional on the triples, the measurements have independent randomness. Assume the circular phase distance in each pair is at most $`\eta\lt \pi/2`$, and write $`\kappa=\cos\eta`$.

For $`D\ge4`$ and $`T>0`$, the minimax squared risk in this model is

```math
\Theta_\delta\!\left(\min\left\{1,\max\left\{
  (\kappa^2 a^4 T)^{-2},\ (\kappa^2 a^4 D T)^{-1}
\right\}\right\}\right).
```

Constants depend only on the interior-band parameter $`\delta`$. The same visibility and cost conventions apply as in the main model. If $`\eta\ge\pi/2`$, the risk is bounded below by a positive band-dependent constant at every budget and depth. The low-visibility depth obstruction for $`D\le3`$ also applies in this larger class because it contains pairs with identical fringes.

### Constructive bound

Use the same random tags and [difference scores](paired-invariant.md#products-of-adjacent-differences). Put $`w=m\theta`$, $`q=\cos w`$, $`x=(X_1,X_2)^\mathsf{T}`$, $`y=(X'_1,X'_2)^\mathsf{T}`$, and $`z=(X'_0+X'_2,X'_1+X'_3)^\mathsf{T}`$. Let $`v_\ell`$ be the corresponding two central expected differences for fringe $`\ell`$. Conditional on earlier blocks and the two triples,

```math
\mathbb E[xy^\mathsf{T}]=v_1v_2^\mathsf{T},
\qquad \mathbb E[xz^\mathsf{T}]=2q\,v_1v_2^\mathsf{T}.
```

The second equality uses the harmonic recurrence on the second shot alone. The matrices preserve four cross products. Their individual expectations can change sign, so estimate the matrices before selecting a denominator.

Set $`W_q=\begin{pmatrix}1&-q\\-q&1\end{pmatrix}`$. The first differences have the form $`-2A_\ell\sin(w/2)\sin(\phi_\ell+(i+1/2)w)`$. Writing $`\alpha_\ell=\phi_\ell+3w/2`$, the central sines are $`\sin\alpha_\ell`$ and $`q\sin\alpha_\ell+\sin w\cos\alpha_\ell`$. Substituting these gives the exact identity

```math
\operatorname{tr}(W_q v_1 v_2^\mathsf{T})
=4A_1A_2\sin^2(w/2)\,\sin^2 w\,\cos(\phi_1-\phi_2).
```

If $`\operatorname{dist}(w,\pi\mathbb Z)\ge\gamma`$, this trace is at least $`b'_{\gamma}a^2\kappa`$, with $`b'_{\gamma}=4\sin^2(\gamma/2)\sin^2\gamma`$. The same bound holds for the average of predictable mean matrices because the weight $`W_q`$ is fixed across the group. Its entries have total absolute sum at most four, so at least one entry of that average has magnitude at least $`b'_{\gamma}a^2\kappa/4`$.

Form the sample averages $`\overline M`$ of $`xy^\mathsf{T}`$ and $`\overline N`$ of $`xz^\mathsf{T}`$. Pick the largest-magnitude entry of $`\overline M`$. If its magnitude is below $`b'_{\gamma}a^2\kappa/8`$, return the midpoint of the current angle interval. Otherwise use the ratio $`\overline N_{ij}/(2\overline M_{ij})`$ at that entry, project to the cosine image of the interval and invert. The processor needs no value of $`q`$ to choose the entry or apply the floor. Bounded martingale concentration and a union bound over the four centered entries of $`\overline M`$ control the floor failure. A second union bound applies to the four mean-zero entries of $`\overline N-2q\overline M`$, so it controls the numerator at the selected entry too. This gives a tail $`C\exp(-c_\gamma N a^4\kappa^2 m^2 u^2)`$ for angle error exceeding $`u`$ on the localized branch. Adjusting the constants in the [acquisition schedule](resource-frontier.md) and replacing each $`a^4`$ there by $`a^4\kappa^2`$ gives the stated upper bound under the same hard caps.

### Lower bound and exact phase boundary

Choose zero offsets, both amplitudes $`a`$, an independent uniform first phase and a second phase equal to the first plus an independent choice of $`+\eta`$ or $`-\eta`$, each with probability one half. Draw both phases before the pair. The first bit is fair. Averaging the two second-shot phases and integrating the first-shot posterior as in the [least-favorable experiment](converse.md#a-least-favorable-two-shot-experiment) gives

```math
\mathbb E[Y_2\mid y_1,t_1,t_2]
= \frac{y_1a^2\kappa}{2}\cos((t_2-t_1)\theta).
```

The formula also holds when the second timing is chosen after the first report. Conditional probabilities are in $`[1/4,3/4]`$, and the chain-rule bound becomes $`C a^4\kappa^2T\min\{\Delta,D\Delta^2\}`$ at frequency separation $`\Delta`$. The two-point testing argument gives the matching lower bound. At $`\eta=\pi/2`$, this experiment produces a fair second bit conditional on the first record and all chosen timings, hence the entire record has the same law at every frequency. The same environment is allowed at any larger phase bound.

## Changes that can react to the first shot

Now allow the second triple to depend on the first outcome and its timing, provided the triple is fixed **before the freshly randomized second tag**. The [conditional recurrence](paired-invariant.md#products-of-adjacent-differences) still makes $`R-2qS`$ mean zero, since one can condition on the whole first record and the second triple before sampling $`X'`$. However, this alone gives no floor for $`S`$. A changed offset by itself has no effect on the difference scores or the denominator, even if it depends on the first record.

For a sufficient positive-denominator condition, assume on the localized branch that the two triples obey

```math
|A_2-A_1|+A_1\operatorname{dist}_{2\pi}(\phi_2,\phi_1)
\ \le\ \frac{b_\gamma}{16} A_1^2,
\qquad b_\gamma=4\sin^2(\gamma/2)(1-\cos\gamma).
```

Changing phase or amplitude by the stated amounts changes each expected difference by at most twice the left side, by the 1-Lipschitz property of cosine. Conditional on the first triple before the first tag, $`\mathbb E|X_i|=2`$ because $`|Y|=1`$ and precisely two tags contribute. Thus the conditional mean of $`S`$ differs from the identical-fringe denominator by at most eight times the left side. Its mean remains at least $`b_\gamma A_1^2/2`$. The same scalar estimator and hard-budget schedule work up to constants. In particular, a phase-only cap of $`b_\gamma a/16`$ or an amplitude-only cap of $`b_\gamma a^2/16`$ is sufficient at all used spacings, with $`\gamma=\delta/4`$ as in the main schedule.

Two exact erasure mechanisms show the order of these caps when $`a`$ is small.

- **Phase only.** Use $`0\lt a\lt 1`$, zero offsets, fixed amplitude $`a`$ and a fresh uniform first phase $`\phi`$. After first depth $`t_1`$ and first report $`y_1`$, set $`\phi_2=\phi+y_1a\sin(t_1\theta+\phi)\pmod{2\pi}`$. The increasing circle map has derivative $`1+y_1a\cos(t_1\theta+\phi)`$, exactly the first posterior density relative to uniform. Its pushforward of that posterior is uniform. At any second depth chosen from the observed past, the second report is therefore fair. The drift never exceeds $`a`$ radians.
- **Amplitude only.** Use zero offsets and keep the first uniform phase unchanged. Set $`A_1=a`$ and $`A_2=a(1+a)/(1+y_1a\cos(t_1\theta+\phi))`$ after the first record. For $`0\lt a\le\sqrt{2}-1`$ this is in $`[a,1]`$ and the change is at most $`2a^2/(1-a)`$. Multiplying $`A_2`$ by the first posterior density cancels its dependence on $`\phi`$. The second mean is therefore the uniform mean of a cosine times a constant, which is zero at every selected depth.

In both cases the first bit was fair and repeated blocks remain uninformative at every frequency. These examples use knowledge of the first timing and report, and the nuisance is allowed to depend on the true frequency in the minimax model. The smaller causal tolerances and the constant precommitted phase boundary concern different timing assumptions.

Privacy of the second tag also has a direct role. If the second offset can be chosen after that tag is revealed, let $`\phi`$ be uniform, $`A_1=A_2=a\le1/2`$, $`c_1=0`$, $`\phi_1=\phi_2=\phi`$, and choose $`c_2=-a\cos(t_2\theta+\phi)`$. The first bit is fair after phase averaging, and the second bit is fair even conditional on the latent phase and all previous observations. This erasure uses only an offset change once the second timing is available.

## Visibility that depends on interrogation length

The difference recurrence uses a harmonic with one amplitude over each shot's possible depths. A lower bound on visibility at every depth alone does not give that recurrence. For a finite cap $`D\ge1`$, set $`\theta_0=\pi/2`$, $`\theta_1=\pi/2+h`$ and $`\phi=\pi/4`$ at both frequencies. Choose $`h=\min\{(\pi/2-\delta)/2,1/(16D)\}`$. At the first frequency use amplitude $`1/2`$. At the second use the precommitted profile

```math
A(t)=\frac{\cos(t\theta_0+\pi/4)}{2\cos(t\theta_1+\pi/4)},\qquad t\in\{0,\ldots,D\}.
```

At all allowed depths the numerator has modulus $`1/\sqrt2`$ and its change in the denominator's cosine is at most $`1/16`$. The ratio is positive and $`1/4\le A(t)\le1`$. With zero offsets, the two mean profiles coincide and all records have identical laws. Thus this unrestricted duration-dependent model permits an error floor of order $`D^{-2}`$ at fixed $`\delta`$ and $`a\le1/4`$, even when both complete amplitude profiles are fixed before any timing draws.

A specified envelope can instead be accounted for. For example, with known common factor $`r^t`$, $`0\lt r\le1`$, and means $`c_\ell+A_\ell r^t\cos(t\theta+\phi_\ell)`$, write $`s=r^m`$. Each expected difference is the real part of $`A_\ell e^{i\phi_\ell}(se^{iw}-1)(se^{iw})^i`$. Replacing each score $`X_i`$ and $`X'_i`$ by its value divided by $`s^i`$ restores the recurrence. Because $`|se^{iw}-1|\ge|\sin w|`$, its normalized harmonic amplitude remains bounded below on the localized branch. The score range grows as $`s^{-3}`$, so this algebraic correction does not give the uniform no-envelope resource law or an optimal envelope-dependent schedule.

Clements and coauthors use synchronous parity to compare two optical clocks, with explicit differential phase and a probe-duration contrast model. Their Eqs. (2)–(4) separate the surviving differential fringe from an averaged-out common term and obtain an optimum interrogation time in their decay model. The privately timed sequential receiver here gives uniform guarantees over allowed phase pairs and quantifies outcome-dependent drift separately. [Clements et al.](https://arxiv.org/abs/2007.02193)
