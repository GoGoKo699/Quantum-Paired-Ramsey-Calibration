# Quantum Paired Ramsey Calibration

How long must a qubit's preparation and readout stay stable to identify its rotation angle? Two successive binary shots suffice even if the preparation and readout change arbitrarily between pairs. A single shot per stability window can be completely uninformative.

## Calibrate with one qubit

1. Choose an interrogation spacing from the current frequency interval. In each pair, independently draw two private interrogation lengths from $`\{0,m,2m,3m,4m\}`$.
2. For each length, freshly prepare the qubit, repeat the native rotation, and record one binary report with the same readout setting.
3. Use the two tagged reports to estimate products of adjacent Ramsey differences. Their recurrence gives the cosine of the amplified angle. Use shorter spacings to select the branch and longer spacings to refine the estimate.

The [paired recurrence](science/paired-invariant.md) cancels the unknown offset, phase and contrast in each pair's expected scores. The [resource law](science/resource-frontier.md) counts every rotation and every shot, including shots at length zero.

## Precision and stability

Let $a$ be a visibility floor, $T$ the hard budget and $D$ the maximum number of native rotations in a shot. For a fixed interior angle interval $[\delta,\pi-\delta]$ and $D\geq 4$, the optimal worst-case mean-square angle error has order

```math
\min\left\{1,\max\left\{\frac{1}{a^8T^2},\frac{1}{a^4DT}\right\}\right\}.
```

At fixed visibility this is inverse-square in total budget when the depth grows at least linearly with the budget. At fixed depth it is inverse-linear in budget. With a shared fringe, [depth three](science/short-depth.md) permits consistent estimation only at full visibility. At any fixed visibility floor below one, depth four is the minimum. The [converse](science/converse.md) allows adaptive choices of both shot lengths.

The same method tolerates different precommitted preparations and readouts for the two shots. If the phase discrepancy is at most $\eta$ with $0\leq\eta\lt \pi/2$, the optimal law uses $a^4\cos^2\eta$ in place of $a^4$. A discrepancy of $\pi/2$ permits exact indistinguishability. A device that reacts to the first shot can erase the signal with smaller changes. See the [within-pair drift analysis](science/within-pair-drift.md).

## Read and reproduce

| Question | Starting point |
| --- | --- |
| What access and stability does the estimator require? | [Model and guarantees](science/model.md) |
| Why do two random timings reveal a frequency? | [Paired recurrence](science/paired-invariant.md) |
| How do the resource bounds match? | [Estimation schedule](science/resource-frontier.md) and [converse](science/converse.md) |
| How does this relate to spectroscopy and calibration? | [Related work](references/RELATED_WORK.md) |
| How can I check the identities or run the estimator? | [Verification](verification/README.md) |
| Where should I start learning the method? | [Anchor bridge](learning/ANCHOR_BRIDGE.md) and [30 milestones](learning/MILESTONES.md) |

## Scope

The native rotation is fixed and coherent throughout the experiment. The preparation and readout may be uncalibrated, with fresh binary readout randomness conditional on the preparation and measurement parameters. The protocol uses forward repetitions and a single binary setting without retaining a qubit between shots. The resource law is uniform on the specified interior angle interval. Depth-dependent decoherence and angles approaching zero or $\pi$ require separate analyses.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
