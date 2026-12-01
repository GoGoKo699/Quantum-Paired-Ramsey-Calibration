# Estimating one cosine from two-shot records

Fix a positive integer spacing $`m`$ for a group of blocks. In each block draw $`J,J'`$ independently and uniformly from $`\{0,1,2,3,4\}`$. Use depths $`mJ,mJ'`$ and record the corresponding signs $`Y,Y'`$. Draw the timing tags privately after the nuisance triple is fixed. Use a fresh pair of tags in every block.

Write $`w=m\theta`$ and define $`d_i=f((i+1)m)-f(im)`$ for $`0\le i\le3`$. First differences remove the unknown offset $`c`$. Their explicit form is

```math
d_i=-2A\sin(w/2)\sin\bigl(\phi+(i+1/2)w\bigr).
```

Consequently $`d_0+d_2=2\cos(w)d_1`$ and $`d_1+d_3=2\cos(w)d_2`$. Since the phase can change after two bits, estimating a fringe by pooling first moments across blocks would allow the first moments to cancel. The paired scores instead preserve two products from the same fringe.

## Products of adjacent differences

For each shot define the four signed scores

```math
X_i=5Y\bigl(\mathbf 1_{\{J=i+1\}}-\mathbf 1_{\{J=i\}}\bigr),
\qquad
X'_i=5Y'\bigl(\mathbf 1_{\{J'=i+1\}}-\mathbf 1_{\{J'=i\}}\bigr).
```

Then $`\mathbb E[X_i]=\mathbb E[X_i']=d_i`$ conditional on the nuisance triple and the previous blocks. The two vectors factor under that conditioning. Calculate

```math
S=X_1X'_1+X_2X'_2,\qquad
R=X_1(X'_0+X'_2)+X_2(X'_1+X'_3).
```

If $`\mathcal F`$ records earlier completed blocks, then

```math
\mathbb E[S\mid\mathcal F]=\mathbb E[d_1^2+d_2^2\mid\mathcal F],\qquad
\mathbb E[R-2\cos(w)S\mid\mathcal F]=0.
```

Conditioning on the triple first proves both identities, so no distributional assumption on the changing triple is needed. The bounded scores satisfy $`|S|\le50`$ and $`|R|\le100`$. Their scale is set by the timing randomization, independently of $`a`$.

For any real $`x`$, the minimum of $`\sin^2(x)+\sin^2(x+w)`$ as $`x`$ varies is $`1-|\cos w|`$. This gives the pointwise lower bound

```math
d_1^2+d_2^2\ \ge\ 4A^2\sin^2(w/2)\bigl(1-|\cos w|\bigr).
```

Suppose $`\operatorname{dist}(w,\pi\mathbb Z)\ge\gamma`$, for a fixed $`0\lt \gamma\lt \pi/2`$. The right side is at least $`b_\gamma a^2`$, where $`b_\gamma=4\sin^2(\gamma/2)(1-\cos\gamma)>0`$. The recurrence therefore yields a stable cosine estimate despite arbitrary changes in the expected denominator from block to block.

## Finite-sample bound

Let $`I`$ be a closed interval chosen before a group of $`N`$ pairs, with $`\operatorname{dist}(m\vartheta,\pi\mathbb Z)\ge\gamma`$ for every $`\vartheta\in I`$. The map $`\vartheta\mapsto\cos(m\vartheta)`$ is one-to-one there. Write $`\overline R,\overline S`$ for the score averages. If $`\overline S\ge b_\gamma a^2/2`$, project $`\overline R/(2\overline S)`$ onto the image of $`I`$ and invert this map. Otherwise return the midpoint of $`I`$. In both cases the reported estimate belongs to $`I`$.

On histories for which $`\theta\in I`$, and conditional on the observations before the group, the estimate satisfies

```math
\Pr\bigl(|\widehat\theta-\theta|>u\bigr)
\ \le\ 4\exp\bigl(-k_\gamma N a^4 m^2u^2\bigr),\qquad u>0,
```

for a constant $`k_\gamma>0`$. To see this, bounded martingale concentration for the centered $`S`$ scores gives $`\Pr(\overline S\lt b_\gamma a^2/2)\le 2\exp(-c_\gamma N a^4)`$. The score $`R-2\cos(w)S`$ is a bounded martingale difference. On the event that the denominator exceeds the floor, control of its average by $`b_\gamma a^2 m\sin(\gamma)u`$ implies angular error at most $`u`$. Projection cannot increase the cosine error, and the derivative modulus of the inverse map is at most $`1/(m\sin\gamma)`$. For $`u\le\operatorname{diam}(I)\le\pi/m`$ the denominator failure term is bounded by the displayed tail after reducing $`k_\gamma`$. For larger $`u`$ the error event is empty. Integrating the tail gives conditional squared risk at most $`C_\gamma/(Na^4m^2)`$.

The score product gives an $`a^2`$ signal scale from two observations of visibility at least $`a`$. Resolving that scale costs order $`a^{-4}`$ pairs on a fixed cosine branch. See [related work](../references/RELATED_WORK.md) for correlation spectroscopy with a modeled oscillator phase and for stationary spectral reconstruction.
