# Short-depth thresholds and nearly full visibility

Keep the [paired Ramsey interface](model.md) with one shared offset, visibility and phase in both shots. Write $`e=1-a`$ for the offset allowance, since the model imposes $`|c|\le 1-A\le e`$. For any fixed $`0\lt \delta\lt \pi/2`$, two short-depth conclusions complete the depth picture:

| Depth cap | Minimax squared error |
| --- | --- |
| $`D\le2`$ | $`\Theta_\delta(1)`$ for every $`0\lt a\le1`$, including $`a=1`$ |
| $`D=3`$ | $`\Theta_\delta\!\bigl(\min\{1,(1-a)^2+T^{-1}\}\bigr)`$ for every $`0\lt a\le1`$ |

At $`T=0`$ the depth-three expression is interpreted as constant order. Constants depend only on $`\delta`$. These results use the original shared configuration, fresh conditional outcomes and private timing draws. At full visibility the offset is forced to vanish, so depth three permits consistent estimation. Any fixed visibility floor below one leaves a depth-three error floor. The [depth-four construction](resource-frontier.md) still permits consistency in that case.

## Depth two leaves an exact reflection ambiguity

Take $`\theta_- = \pi/2-h`$ and $`\theta_+ = \pi/2+h`$ for some fixed $`0\lt h\lt \pi/2-\delta`$. At each of these frequencies, choose the constant configuration $`c=0`$, $`A=a`$, $`\phi=\pi/2-\theta`$. The means at depths $`0,1,2`$ are

```math
\bigl(a\sin\theta,0,-a\sin\theta\bigr).
```

Since $`\sin\theta_- = \sin\theta_+`$, every allowed shot has the same conditional law under the two frequencies. This remains true for each separately drawn bit and for adaptive timing inside a pair. Hence the two transcript laws agree exactly. A midpoint estimate has bounded risk, and any estimate under the common law has worst-case squared risk at least $`h^2`$.

## Depth-three lower bound

For an angle $`\vartheta`$ with phase $`\phi=-3\vartheta/2`$, the four means have the form $`(u,u+v,u+v,u)`$, where

```math
u=c+A\cos(3\vartheta/2),\qquad
v=2A\sin\vartheta\sin(\vartheta/2).
```

At $`\theta_0=\pi/2`$ take $`A_0=(1+a)/2`$ and $`c_0=0`$. This fixes $`u=-A_0/\sqrt2`$ and $`v=\sqrt2 A_0`$. Keep the same four means at $`\theta_1=\theta_0+\kappa_\delta e`$ by setting

```math
A_1=\frac{v}{2\sin\theta_1\sin(\theta_1/2)},\qquad
c_1=u-A_1\cos(3\theta_1/2),\qquad
\phi_1=-3\theta_1/2.
```

Here $`\kappa_\delta>0`$ is a fixed constant small enough to ensure feasibility for every $`a`$. In detail, take a closed neighborhood of $`\pi/2`$ inside $`\Theta_\delta`$ where both sines in the denominator are positive. For $`A_0\in[1/2,1]`$ the defining functions for $`A_1`$ and $`c_1`$ have uniformly bounded derivatives there, since their denominators are bounded away from zero and $`|u|,|v|`$ are bounded. Reducing $`\kappa_\delta`$ so that $`\theta_1`$ remains in this neighborhood and the sum of the two derivative bounds times $`\kappa_\delta`$ is at most $`1/2`$ gives

```math
|A_1-A_0|+|c_1|\le e/2,\qquad
A_1\ge A_0-e/2=a,\qquad
A_1+|c_1|\le A_0+e/2=1.
```

The same four conditional means give the same law for every two-shot record, including adaptive choices. For $`e>0`$ the resulting identical-law lower bound is $`\kappa_\delta^2 e^2/4`$. Independently, the [two-shot divergence bound](converse.md#hard-time-and-depth-bounds) applies at $`D=3`$. There, $`D_{\rm KL}\le C a^4 T D\Delta^2\le 3C T\Delta^2`$. Choosing $`\Delta`$ of order $`\min\{1,T^{-1/2}\}`$ gives a lower bound of order $`\min\{1,T^{-1}\}`$. Taking the larger of the two lower bounds proves the stated depth-three rate from below.

## Depth-three estimator near full visibility

For each pair draw both depths independently and uniformly from $`\{0,1,2,3\}`$ after the configuration is selected. Let $`f_i=c+A\cos(i\theta+\phi)`$ and put $`q=\cos\theta`$. Each shot supplies four scores of the form $`Z_i=4Y\mathbf 1_{\{t=i\}}`$. These have conditional means $`f_i`$ given the block configuration and give the product expectations $`\mathbb E[Z_i Z'_j\mid c,A,\phi]=f_if_j`$ for the two shots. Form the bounded scores

```math
S=Z_1Z'_1+Z_2Z'_2,\qquad
R=Z_1(Z'_0+Z'_2)+Z_2(Z'_1+Z'_3).
```

The recurrence now applies to the raw means after accounting for the offset:

```math
f_i+f_{i+2}=2q f_{i+1}+2(1-q)c.
```

It follows that $`\mathbb E[S\mid c,A,\phi]=f_1^2+f_2^2`$ and $`\mathbb E[R-2qS\mid c,A,\phi]=2(1-q)c(f_1+f_2)`$. Since $`|f_i|\le1`$ and $`|c|\le e`$, the latter magnitude is at most $`8e`$, including after conditioning on the earlier record alone.

Let $`b=1-\cos\delta>0`$. The minimum over $`x`$ of $`\cos^2(x)+\cos^2(x+\theta)`$ is $`1-|q|\ge b`$. The triangle inequality therefore gives

```math
\sqrt{f_1^2+f_2^2}\ \ge\ A\sqrt{b}-\sqrt2|c|.
```

If $`e\le \min\{1/2,\sqrt b/(4\sqrt2)\}`$, then $`A\ge1/2`$ and the right side is at least $`\sqrt b/4`$. Thus the predictable expectation of every $`S`$ is at least $`b/16`$ in this regime, even under causal changes of the nuisance.

Use $`N=\lfloor T/8\rfloor`$ pairs, which fit the hard budget because each shot costs at most four. If the sample average $`\overline S\ge b/32`$, estimate $`q`$ by projecting $`\overline R/(2\overline S)`$ onto the cosine image of $`\Theta_\delta`$, then invert the cosine. For a smaller denominator, return the midpoint of the band. When $`T\lt 16`$ or the visibility is outside the above regime, use the midpoint immediately.

To bound the risk, subtract the conditional expectation from each $`S`$ and $`R-2qS`$. These centered scores are bounded martingale differences. Their sample averages have second moments at most $`C/N`$ by orthogonality. The probability of a denominator below $`b/32`$ is therefore at most $`C_\delta/N`$. When the denominator exceeds this floor, the projected cosine error has magnitude at most

```math
\frac{16}{b}\bigl(8e+|M_N|\bigr),
```

where $`M_N`$ is the average centered $`R-2qS`$ score. The inverse cosine on the band multiplies this by at most $`1/\sin\delta`$. The bounded error on the denominator failure event and the second moment of $`M_N`$ give risk at most $`C_\delta(e^2+1/N)`$. If $`T\ge16`$, then $`N\ge T/16`$. In the remaining regimes, $`e^2+T^{-1}`$ is already lower-bounded by a positive $`\delta`$-dependent constant, so the midpoint has the required order. This proves the uniform upper bound.

See [the paired invariant](paired-invariant.md) for the depth-four protocol, which removes the offset exactly using adjacent differences. See [related work](../references/RELATED_WORK.md) for context on time-domain spectral calibration.
