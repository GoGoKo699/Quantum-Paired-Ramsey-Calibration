"""Reproduce independent finite checks for Paired Ramsey Calibration."""

from __future__ import annotations

import json
import math
import random

from paired_ramsey import (
    Configuration,
    SyntheticSource,
    contrasts,
    estimate,
    invert_cosine,
    make_plan,
    maximum_pair_cost,
    pair_scores,
    select_spacing,
)


def means(u: float, offset: float, amplitude: float, phase: float) -> list[float]:
    return [offset + amplitude * math.cos(j * u + phase) for j in range(5)]


def differences(values: list[float]) -> list[float]:
    return [right - left for left, right in zip(values, values[1:])]


def enumerate_scores(left: list[float], right: list[float]) -> tuple[float, float]:
    s_mean = r_mean = 0.0
    for a, mu in enumerate(left):
        for b, nu in enumerate(right):
            for y in (-1, 1):
                for y_prime in (-1, 1):
                    weight = (1 + y * mu) * (1 + y_prime * nu) / 100
                    s, r = pair_scores(a, y, b, y_prime)
                    assert abs(s) <= 50 and abs(r) <= 50
                    s_mean += weight * s
                    r_mean += weight * r
    return s_mean, r_mean


def verify_scores() -> dict[str, float | int]:
    rng = random.Random(1928)
    max_residual = 0.0
    min_floor_ratio = math.inf
    cases = 300
    for _ in range(cases):
        u = rng.uniform(-13, 17)
        amplitude = rng.uniform(0.05, 1)
        offset = rng.uniform(amplitude - 1, 1 - amplitude)
        values = means(u, offset, amplitude, rng.uniform(-math.pi, math.pi))
        d = differences(values)
        s, r = enumerate_scores(values, values)
        max_residual = max(
            max_residual,
            abs(s - d[1]**2 - d[2]**2),
            abs(r - 2 * math.cos(u) * s),
            abs(d[0] + d[2] - 2 * math.cos(u) * d[1]),
            abs(d[1] + d[3] - 2 * math.cos(u) * d[2]),
        )
        for index in range(4):
            expected = sum(contrasts(tag, 1)[index] * value / 5 for tag, value in enumerate(values))
            max_residual = max(max_residual, abs(expected - d[index]))
        floor = 4 * amplitude**2 * math.sin(u / 2)**2 * (1 - abs(math.cos(u)))
        assert s >= floor - 1e-13
        if floor > 1e-12:
            min_floor_ratio = min(min_floor_ratio, s / floor)
    assert max_residual < 1e-13
    return {"cases": cases, "maximum_residual": max_residual, "minimum_floor_ratio": min_floor_ratio}


def verify_branch_selection() -> dict[str, float | int]:
    rng = random.Random(630)
    max_residual = 0.0
    cases = 1200
    for _ in range(cases):
        delta = rng.uniform(0.03, 1.55)
        level = rng.randrange(12)
        radius = math.ldexp(delta / 16, -level)
        midpoint = rng.uniform(delta, math.pi - delta)
        bracket = max(delta, midpoint - radius), min(math.pi - delta, midpoint + radius)
        spacing = select_spacing(level, bracket)
        assert spacing in (1 << level, (1 << level) + 1)
        center = sum(bracket) / 2
        assert abs(math.remainder(spacing * center, math.pi)) >= delta / 2 - 1e-12
        for theta in [bracket[0], bracket[1], rng.uniform(*bracket)]:
            assert abs(math.remainder(spacing * theta, math.pi)) >= 3 * delta / 8 - 1e-12
            recovered = invert_cosine(math.cos(spacing * theta), spacing, bracket)
            max_residual = max(max_residual, abs(recovered - theta))
    assert max_residual < 1e-12
    return {"cases": cases, "maximum_inversion_residual": max_residual}


def verify_depth_witness() -> dict[str, float | int]:
    angle_a, angle_b = math.pi / 2, math.pi / 2 + 0.2
    min_separation = math.inf
    max_residual = 0.0
    for visibility in (0.025, 0.125, 0.25):
        rows = []
        for theta in (angle_a, angle_b):
            amplitude = visibility / (math.sin(theta) * math.sin(theta / 2))
            offset = -amplitude * math.cos(3 * theta / 2)
            assert amplitude >= visibility and abs(offset) + amplitude <= 1
            row = means(theta, offset, amplitude, -3 * theta / 2)
            residual = max(abs(u - v) for u, v in zip(row, [0, 2 * visibility, 2 * visibility, 0]))
            max_residual = max(max_residual, residual)
            rows.append(row)
        min_separation = min(min_separation, abs(rows[0][4] - rows[1][4]))
    assert max_residual < 1e-14 and min_separation > 0.01
    return {"maximum_depth_three_residual": max_residual, "minimum_depth_four_gap": min_separation}


def verify_short_depth() -> dict[str, float | int]:
    rng = random.Random(23)
    max_reflection_residual = max_matching_residual = max_raw_residual = 0.0
    cases = 0
    for delta in (0.2, 0.8, 1.4, 1.55):
        midpoint = math.pi / 2
        h = (midpoint - delta) / 2
        kappa = min(0.05, h)
        b = 1 - math.cos(delta)
        for visibility in (0.01, 0.25, 0.5, 0.8, 0.97, 0.999, 1.0):
            left_theta, right_theta = midpoint - h, midpoint + h
            left = means(left_theta, 0, visibility, midpoint - left_theta)
            right = means(right_theta, 0, visibility, midpoint - right_theta)
            max_reflection_residual = max(
                max_reflection_residual, *(abs(x - y) for x, y in zip(left[:3], right[:3]))
            )

            slack = 1 - visibility
            a0 = (1 + visibility) / 2
            theta = midpoint + kappa * slack
            a1 = math.sqrt(2) * a0 / (2 * math.sin(theta) * math.sin(theta / 2))
            c1 = -a0 / math.sqrt(2) - a1 * math.cos(3 * theta / 2)
            assert a1 >= visibility - 1e-14 and abs(c1) + a1 <= 1 + 1e-14
            initial = means(midpoint, 0, a0, -3 * midpoint / 2)
            matched = means(theta, c1, a1, -3 * theta / 2)
            max_matching_residual = max(
                max_matching_residual, *(abs(x - y) for x, y in zip(initial[:4], matched[:4]))
            )

            for _ in range(20):
                angle = rng.uniform(delta, math.pi - delta)
                amplitude = rng.uniform(visibility, 1)
                offset = rng.uniform(amplitude - 1, 1 - amplitude)
                phase = rng.uniform(-math.pi, math.pi)
                f = means(angle, offset, amplitude, phase)
                q = math.cos(angle)
                expected_s = expected_r = 0.0
                for i in range(4):
                    for j in range(4):
                        for first in (-1, 1):
                            for second in (-1, 1):
                                product = 16 * first * second
                                weight = (1 + first * f[i]) * (1 + second * f[j]) / 64
                                if (i, j) in ((1, 1), (2, 2)):
                                    expected_s += weight * product
                                if (i, j) in ((1, 0), (1, 2), (2, 1), (2, 3)):
                                    expected_r += weight * product
                bias = 2 * (1 - q) * offset * (f[1] + f[2])
                max_raw_residual = max(
                    max_raw_residual,
                    abs(expected_s - (f[1]**2 + f[2]**2)),
                    abs(expected_r - 2 * q * expected_s - bias),
                )
                assert abs(bias) <= 8 * slack + 1e-14
                if slack <= min(0.5, math.sqrt(b) / (4 * math.sqrt(2))):
                    assert expected_s >= b / 16 - 1e-14
                cases += 1
    assert max(max_reflection_residual, max_matching_residual, max_raw_residual) < 1e-13
    return {
        "raw_moment_cases": cases,
        "maximum_depth_two_gap": max_reflection_residual,
        "maximum_depth_three_matching_gap": max_matching_residual,
        "maximum_raw_moment_residual": max_raw_residual,
    }


def verify_uniform_phase() -> dict[str, float | int]:
    theta, amplitude = 0.841, 0.89
    cases = 0
    max_residual = 0.0
    for t1 in (0, 1, 4, 10):
        for y in (-1, 1):
            # This policy reacts to the first shot before choosing t2.
            t2 = (2 * t1 + (7 if y == 1 else 11)) % 17
            marginal = conditional_numerator = causal_numerator = 0.0
            samples = 512
            for j in range(samples):
                phase = 2 * math.pi * j / samples
                probability = (1 + y * amplitude * math.cos(t1 * theta + phase)) / 2
                marginal += probability / samples
                conditional_numerator += probability * amplitude * math.cos(t2 * theta + phase) / samples
                # If changes are allowed after the first shot, this phase map
                # takes its posterior back to uniform without lowering contrast.
                phase_2 = phase + y * amplitude * math.sin(t1 * theta + phase)
                causal_numerator += probability * amplitude * math.cos(t2 * theta + phase_2) / samples
            expected = y * amplitude**2 * math.cos((t2 - t1) * theta) / 2
            max_residual = max(
                max_residual,
                abs(marginal - 0.5),
                abs(conditional_numerator / marginal - expected),
                abs(causal_numerator / marginal),
            )
            cases += 1
    assert max_residual < 1e-14
    return {"cases": cases, "maximum_residual": max_residual}


def verify_precommitted_drift() -> dict[str, float | int]:
    rng = random.Random(1137)
    max_residual = 0.0
    min_normalized_margin = math.inf
    cases = 600
    for _ in range(cases):
        phase_a = rng.uniform(-math.pi, math.pi)
        phase_b = phase_a + rng.uniform(-1.4, 1.4)
        a, b = rng.uniform(0.1, 1), rng.uniform(0.1, 1)
        u = rng.uniform(0.17, math.pi - 0.17)
        x = differences(means(u, rng.uniform(a - 1, 1 - a), a, phase_a))
        y = differences(means(u, rng.uniform(b - 1, 1 - b), b, phase_b))
        q = math.cos(u)
        targets = y[0] + y[2], y[1] + y[3]
        for i in (1, 2):
            for j in (1, 2):
                max_residual = max(max_residual, abs(x[i] * targets[j - 1] - 2 * q * x[i] * y[j]))
        tr = x[1] * y[1] + x[2] * y[2] - q * (x[1] * y[2] + x[2] * y[1])
        factor = 4 * a * b * math.sin(u / 2)**2 * math.sin(u)**2
        max_residual = max(max_residual, abs(tr - factor * math.cos(phase_a - phase_b)))
        min_normalized_margin = min(min_normalized_margin, tr / factor)
    assert max_residual < 1e-13
    assert min_normalized_margin >= math.cos(1.4) - 1e-13
    return {
        "cases": cases,
        "maximum_residual": max_residual,
        "minimum_normalized_margin": min_normalized_margin,
    }


def verify_budget() -> dict[str, int]:
    cases = 0
    for depth in (4, 7, 8, 12, 48, 233, 4096):
        for budget in (0, 9, 10, 500, 10**8, 10**13, 10**17):
            for visibility in (0.1, 0.75, 1):
                config = Configuration(budget, depth, visibility, 1.2)
                plan = make_plan(config)
                assert plan.front_budget <= budget // 2
                if plan.terminal_level is not None:
                    assert len(plan.coarse_pairs) == 1 + plan.terminal_level
                    assert 4 * ((1 << plan.terminal_level) + 1) <= depth
                    recomputed = maximum_pair_cost(1) * plan.coarse_pairs[0]
                    recomputed += sum(
                        maximum_pair_cost((1 << level) + 1) * count
                        for level, count in enumerate(plan.coarse_pairs[1:])
                    )
                    assert recomputed == plan.front_budget
                cases += 1

    large = make_plan(Configuration(10**17, 4096, 0.95, 1.2))
    assert large.terminal_level is not None and large.terminal_level >= 2
    tiny = Configuration(10, 4, 1.0, 0.1)
    events = []

    def begin_block():
        events.append("commit")

        def shot(depth):
            events.append(f"shot at {depth}")
            return -1

        return shot

    class MaxTiming:
        def randrange(self, stop: int) -> int:
            events.append("draw")
            return stop - 1

    result = estimate(tiny, begin_block, timing_rng=MaxTiming())
    assert events == ["commit", "draw", "draw", "shot at 4", "shot at 4"]
    assert result.charged_cost == 10 and result.charged_shots == 2
    assert estimate(Configuration(9, 4, 1, 0.1), begin_block).charged_shots == 0
    return {"plans_checked": cases, "worst_case_boundary_cost": result.charged_cost}


def verify_sample_run() -> dict[str, float | int | list[int]]:
    config = Configuration(1500000, 48, 0.95, 1.35)
    theta = 1.55
    source = SyntheticSource(theta, config.visibility, seed=19)
    result = estimate(
        config, source.begin_block, timing_rng=random.Random(20), demo_pairs_per_log=1200
    )
    assert source.cost == result.charged_cost <= config.budget
    assert source.maximum_depth <= config.depth and source.shots == result.charged_shots
    assert sum(stage.charged_cost for stage in result.stages) == result.charged_cost
    assert len(result.stages) >= 3 and result.stages[-1].spacing > 1
    for earlier, later in zip(result.stages, result.stages[1:]):
        assert earlier.bracket[0] <= later.bracket[0] <= later.bracket[1] <= earlier.bracket[1]
    error = abs(result.angle - theta)
    assert error < 0.03
    return {
        "absolute_error": error,
        "charged_cost": result.charged_cost,
        "charged_shots": result.charged_shots,
        "spacings": [stage.spacing for stage in result.stages],
    }


def main() -> None:
    print(json.dumps({
        "pair_scores": verify_scores(),
        "cosine_branches": verify_branch_selection(),
        "depth_threshold": verify_depth_witness(),
        "short_depth": verify_short_depth(),
        "uniform_phase": verify_uniform_phase(),
        "precommitted_drift": verify_precommitted_drift(),
        "hard_budget": verify_budget(),
        "empirical_example": verify_sample_run(),
    }, indent=2))


if __name__ == "__main__":
    main()
