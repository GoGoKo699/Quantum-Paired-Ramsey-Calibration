# Learning milestones

The first 11 milestones build the single-qubit experiment and the tools for interpreting its reports. The next 19 follow the project from the paired score to the resource frontier, impossibility results and practical scope. See the [educational anchor](ANCHOR.md) and the [worked bridge](ANCHOR_BRIDGE.md) for entry points.

## Background and preliminaries

### M01 — Accumulating a rotation

- **Question.** What changes when an equatorial qubit experiences the same rotation $`t`$ times?
- **Understanding target.** Predict the angle added by zero, one and three applications and identify the unknown angle per application.
- **Connection.** Repeated forward rotation is the physical source of amplification. Start with [anchor § III.A, Eq. (III.1)](ANCHOR.md) and the [model](../science/model.md).

### M02 — From binary outcomes to a signal

- **Question.** How does the mean of a signed report determine the two outcome probabilities?
- **Understanding target.** Convert a mean of $`1/3`$ into probabilities for the signs and reconstruct the mean from those probabilities.
- **Connection.** Uses M01 to link the rotated qubit to a measured statistic. See [anchor § I, Eqs. (I.1)–(I.2)](ANCHOR.md) and the [model](../science/model.md).

### M03 — The shape of an imperfect Ramsey fringe

- **Question.** What does each of the nuisance parameters $`c,A,\phi`$ do to the response as the duration changes?
- **Understanding target.** Identify a vertical shift, a change of fringe visibility and a phase shift in three modified response laws. Explain why $`|c|+A\le 1`$ keeps both probabilities valid.
- **Connection.** Uses M01–M02 to interpret the [affine cosine model](../science/model.md). The [anchor bridge](ANCHOR_BRIDGE.md) distinguishes the project’s visibility from the anchor’s angle notation.

### M04 — An interior band of angles

- **Question.** Why does the angle band matter for an experiment that uses cosine?
- **Understanding target.** State where cosine is injective over the base band and identify the poor sensitivity at its extrema. Distinguish unknown frequency from unknown initial phase.
- **Connection.** Uses M03 to identify the inverse problem before introducing amplified aliases. See the [model](../science/model.md) and the [anchor bridge](ANCHOR_BRIDGE.md).

### M05 — Two quadratures and wrapped angles

- **Question.** How do cosine and sine together resolve the phase of a fringe, and why can a long experiment still be ambiguous?
- **Understanding target.** Give two frequencies that agree at repeat count $`k>1`$ but differ at count one. Explain how short sequences can select the correct long-sequence branch.
- **Connection.** Uses M01 and M04. Read the [anchor’s two experimental families and sequence construction](ANCHOR.md), then locate the available timing controls in the [project model](../science/model.md).

### M06 — What stays stable within a pair

- **Question.** What can the device change between blocks, and what must it hold fixed across two shots?
- **Understanding target.** Draw the order of the past transcript, nuisance choice, timing randomization and fresh reports. Correctly classify a nuisance choice based on the preceding block and one based on the current private timing.
- **Connection.** Uses M03 to place the nuisance in the actual [causal model](../science/model.md).

### M07 — Conditional independence and products

- **Question.** When does multiplying two random scores give the product of their mean values?
- **Understanding target.** Condition on a shared nuisance triple and factor a cross-shot product. Explain why predicting the second report from the first can still be possible when the nuisance has been averaged out.
- **Connection.** Uses M02 and M06. This distinction supports the [paired construction](../science/paired-invariant.md) and the [lower-bound experiment](../science/converse.md).

### M08 — Charging preparation, readout and depth

- **Question.** How is a hard total cost different from a cap on any one shot?
- **Understanding target.** Calculate the cost of a pair at depths zero and four, and decide whether many shallow pairs and one long shot satisfy the same depth limit.
- **Connection.** Uses M01 and M06 to interpret both constraints in the [model](../science/model.md).

### M09 — Concentration with a changing history

- **Question.** What lets an average concentrate when its conditional mean can change round by round?
- **Understanding target.** Identify the centered increment of a bounded score and explain why its conditional expectation vanishes even when consecutive nuisance choices depend on the transcript.
- **Connection.** Uses M06–M07 to prepare for concentration in the [paired invariant](../science/paired-invariant.md).

### M10 — Turning estimation into a two-point test

- **Question.** How can two hard-to-distinguish frequencies limit every estimator?
- **Understanding target.** Turn an estimate into a decision between two separated angles and relate a wrong decision to a minimum squared error.
- **Connection.** Uses M02, M04 and M08 to connect likelihoods, charged observations and the [converse](../science/converse.md).

### M11 — Describe the entire estimation task

- **Question.** What exactly can the experimenter choose, and over what does the minimax risk take its worst case?
- **Understanding target.** State the target, report alphabet, timing and cost controls, nuisance timing, visibility promise and loss function in one specification.
- **Connection.** Integrates M01–M10. Use the [model](../science/model.md) to check the specification before following the construction.

## Narrative and innovation

### M12 — Cancel the offset

- **Question.** Which linear combination of nearby mean values removes an unknown additive detector offset?
- **Understanding target.** Form the adjacent differences of a five-point fringe and show that changing only $`c`$ leaves them fixed.
- **Connection.** Uses M03 and M11. See the [difference construction](../science/paired-invariant.md) and the [worked bridge](ANCHOR_BRIDGE.md).

### M13 — Derive the harmonic recurrence

- **Question.** What ratio of difference combinations is shared by all phases at a fixed spacing?
- **Understanding target.** Derive $`d_i+d_{i+2}=2\cos(m\theta)d_{i+1}`$ from the addition identity and identify which factor survives the unknown phase and visibility.
- **Connection.** Uses M01 and M12. The [paired invariant](../science/paired-invariant.md) gives the algebraic step from the fringe to the coefficient.

### M14 — Why two interior differences help

- **Question.** What if one of the middle differences vanishes at the current nuisance phase?
- **Understanding target.** Explain why the two middle differences cannot vanish together away from the relevant resonance and identify the role of the visibility bound in $`d_1^2+d_2^2`$.
- **Connection.** Uses M03 and M13 to distinguish signal size from harmonic identity in the [paired invariant](../science/paired-invariant.md).

### M15 — Estimate a difference with one randomized shot

- **Question.** How can a single random timing represent a difference of two means?
- **Understanding target.** Compute the conditional expectation of $`5Y(\mathbf 1_{J=i+1}-\mathbf 1_{J=i})`$ and explain why the factor five is required.
- **Connection.** Uses M02, M06 and M12. Follow the [score definition](../science/paired-invariant.md).

### M16 — Estimate the quadratic identity with two shots

- **Question.** How can the experiment estimate the numerator and denominator of the recurrence without knowing any individual fringe value?
- **Understanding target.** Expand the two cross-shot score expectations, recover $`d_1^2+d_2^2`$ and its multiple $`2\cos(m\theta)`$, and explain why replacing the second shot by a squared first-shot score would change the expectation.
- **Connection.** Uses M07 and M13–M15. Work through the [paired invariant](../science/paired-invariant.md) and the [numerical bridge example](ANCHOR_BRIDGE.md).

### M17 — Pool pairs with different nuisance parameters

- **Question.** Why does a common ratio survive changes of phase, offset and visibility across the record?
- **Understanding target.** Sum the conditional numerator and denominator identities for two different nuisance triples and identify the common factor with positive total denominator.
- **Connection.** Uses M06 and M16 to explain the gain from pairing. See the [conditional moment identity](../science/paired-invariant.md).

### M18 — Control the empirical ratio

- **Question.** How does clipping the denominator protect a noisy estimate?
- **Understanding target.** Explain how concentration of bounded numerator and denominator scores, combined with expected denominator of order $`a^2`$, gives the $`a^4`$ factor in the exponent of the estimation error bound.
- **Connection.** Uses M09, M14 and M17. See the [ratio concentration argument](../science/paired-invariant.md).

### M19 — Make the first localization

- **Question.** Why can spacing $`m=1`$ provide a global coarse estimate over the prior band?
- **Understanding target.** Explain how the interior band gives both a denominator floor and a unique inverse of cosine, then relate a tolerance in its estimate to a tolerance in the angle.
- **Connection.** Uses M04 and M18. See the [resource frontier](../science/resource-frontier.md).

### M20 — Select a well-conditioned spacing

- **Question.** Why consider successive spacings $`m,m+1`$ instead of relying on only powers of two?
- **Understanding target.** Show that if both $`mx`$ and $`(m+1)x`$ are close to multiples of $`\pi`$, then $`x`$ is close to a multiple of $`\pi`$. Use the current interval’s radius to extend a midpoint separation bound to the entire interval.
- **Connection.** Uses M05 and M19 to select one locally invertible amplified cosine. See the [spacing construction](../science/resource-frontier.md).

### M21 — Refine on a nested branch

- **Question.** How can later estimation be constrained so that an early error causes only bounded damage?
- **Understanding target.** Trace a coarse interval through a successful refinement and through a later failed one. Bound the final error after a first failure using the last interval known to contain the target.
- **Connection.** Uses M18–M20 to supply the mean-square error accounting in the [resource frontier](../science/resource-frontier.md).

### M22 — Budget the stages and final samples

- **Question.** Why do stages use different sample counts, and what controls the largest useful spacing?
- **Understanding target.** Identify the approximate pair cost at spacing $`m`$, explain why earlier-stage failures need smaller probabilities and obtain the order $`\min(D,a^4T)`$ for the terminal spacing in the large-budget regime.
- **Connection.** Uses M08 and M20–M21. Follow the [hard-budget construction](../science/resource-frontier.md).

### M23 — Read the two risk regimes

- **Question.** What does the depth cap change about the best achievable mean-square error?
- **Understanding target.** Compare the two formula terms $`(a^4T)^{-2}`$ and $`(a^4DT)^{-1}`$, locate their crossover and say why a bounded prior band supplies the constant-risk regime.
- **Connection.** Uses M18 and M22 to read the main [resource frontier](../science/resource-frontier.md).

### M24 — Hide the first shot with a uniform phase

- **Question.** How can the device hide one-shot frequency information while preserving visibility in each block?
- **Understanding target.** Average the one-shot law over a uniform phase, then explain why a second shot in the same block can reveal a timing difference.
- **Connection.** Uses M03, M06 and M07. See the [uniform-phase experiment](../science/converse.md).

### M25 — Charge the information of an adaptive pair

- **Question.** How does a converse account for a second timing chosen after seeing the first report?
- **Understanding target.** Identify the posterior first harmonic generated by the first sign and use the conditional second-shot mean to recover the dependence on $`a^2`$ and $`t_2-t_1`$.
- **Connection.** Uses M10, M13 and M24. See the [pair likelihood and divergence bound](../science/converse.md).

### M26 — Match the resource frontier with a lower bound

- **Question.** Why can neither arbitrarily many short pairs nor a few long pairs beat the achieved risk law?
- **Understanding target.** Sum the pair divergences using the total duration and maximum depth, and choose a two-point separation for which the record divergence stays bounded.
- **Connection.** Uses M08, M10 and M25. Compare the [lower bound](../science/converse.md) with the [resource frontier](../science/resource-frontier.md).

### M27 — See why depths zero through three can fail

- **Question.** Can two frequencies generate the same means at every allowed timing when $`D\le3`$?
- **Understanding target.** Verify the matching four-entry fringe law in the low-visibility witness and explain why adaptive timing inside that depth range cannot distinguish the two frequencies.
- **Connection.** Uses M03 and M10. See the [identifiability witness](../science/converse.md) and compare it to the five-point design in the [paired invariant](../science/paired-invariant.md).

### M28 — Relax stability inside a pair

- **Question.** What happens if the nuisance parameters differ between the two measurements of a pair?
- **Understanding target.** Expand the bilinear moments with two sets of differences and check which parts of the pointwise recurrence argument survive under the hypotheses of the drift analysis. Identify where a denominator bound still matters.
- **Connection.** Uses M13–M18 and M24. See the [within-pair drift analysis](../science/within-pair-drift.md).

### M29 — Compare experimental access with the anchor

- **Question.** Which parts of robust phase estimation carry over to this one-setting experiment?
- **Understanding target.** Identify sequence amplification and coarse-to-fine localization in both accounts. Explain why the anchor’s two bounded-error quadrature channels do not follow from the one-setting causal model.
- **Connection.** Uses M05, M17 and M20. Revisit the [anchor](ANCHOR.md) and [bridge](ANCHOR_BRIDGE.md) alongside the [model](../science/model.md).

### M30 — Explain the calibration guarantee and its scope

- **Question.** What combination of physical access, signal construction and information limit determines the result?
- **Understanding target.** Explain how a stable pair, private randomized times and a five-point recurrence make estimation possible, state both risk regimes and identify the visibility, band, depth and information assumptions required by the result.
- **Connection.** Integrates M12–M29. Use the [model](../science/model.md), [invariant](../science/paired-invariant.md), [estimator](../science/resource-frontier.md), [converse](../science/converse.md) and [drift analysis](../science/within-pair-drift.md) to check the account.
