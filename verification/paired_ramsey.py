"""Hard-budget implementation of the common-nuisance paired Ramsey estimator."""

from __future__ import annotations

import argparse
from collections.abc import Callable
from dataclasses import asdict, dataclass
import json
import math
import random
from typing import Protocol


Shot = Callable[[int], int]
BeginBlock = Callable[[], Shot]


class TimingRandomness(Protocol):
    def randrange(self, stop: int) -> int: ...


@dataclass(frozen=True)
class Configuration:
    budget: int
    depth: int
    visibility: float
    delta: float

    def __post_init__(self) -> None:
        if type(self.budget) is not int or self.budget < 0:
            raise ValueError("budget must be a nonnegative integer")
        if type(self.depth) is not int or self.depth < 4:
            raise ValueError("maximum depth must be an integer at least four")
        if not 0 < self.visibility <= 1:
            raise ValueError("visibility must lie in (0, 1]")
        if not 0 < self.delta < math.pi / 2:
            raise ValueError("delta must lie in (0, pi/2)")

    @property
    def denominator_floor(self) -> float:
        gamma = 3 * self.delta / 8
        return 8 * self.visibility**2 * math.sin(gamma / 2)**4


@dataclass(frozen=True)
class Plan:
    terminal_level: int | None
    coarse_pairs: tuple[int, ...]
    front_budget: int


@dataclass(frozen=True)
class Stage:
    spacing: int
    pairs: int
    charged_cost: int
    angle: float
    bracket: tuple[float, float]


@dataclass(frozen=True)
class Estimate:
    angle: float
    charged_cost: int
    charged_shots: int
    stages: tuple[Stage, ...]


def maximum_pair_cost(spacing: int) -> int:
    return 2 + 8 * spacing


def make_plan(
    config: Configuration, *, demo_pairs_per_log: float | None = None
) -> Plan:
    """Reserve at most half the budget before the terminal estimation batch.

    A non-None demo coefficient uses empirical sample counts in place of the
    proof's Hoeffding constants. It changes neither the timing nor the hard cap.
    """
    if demo_pairs_per_log is not None and (
        not math.isfinite(demo_pairs_per_log) or demo_pairs_per_log < 1
    ):
        raise ValueError("demo_pairs_per_log must be finite and at least one")
    best = Plan(None, (), 0)
    max_scale = config.depth // 4 - 1
    floor = config.denominator_floor
    if config.budget < 20 or max_scale < 1 or floor / 2 == 0:
        return best

    log_effective_budget = math.log(config.budget) + 4 * math.log(config.visibility)
    minimum_cosine_gap = config.delta * math.sin(3 * config.delta / 8) / 32
    if minimum_cosine_gap == 0:
        return best
    if demo_pairs_per_log is None:
        log_multiplier = math.log(80000) - 2 * (math.log(floor) + math.log(minimum_cosine_gap))
    else:
        log_multiplier = math.log(demo_pairs_per_log) - 4 * math.log(config.visibility)

    budget_limit = config.budget // 2
    log_limit = math.log(budget_limit)
    for terminal in range(max_scale.bit_length()):
        # Counts and reservations at earlier levels grow when the terminal
        # level increases, so the first unaffordable plan ends the search.
        excess = max(0.0, log_effective_budget - terminal * math.log(2))
        counts = []
        reserve = 0
        spacings = [1, *((1 << level) + 1 for level in range(terminal))]
        for index, spacing in enumerate(spacings):
            log_target = math.log(3) + 3 * (terminal + 1 - index) * math.log(2) + excess
            log_count = log_multiplier + math.log(log_target)
            if log_count >= log_limit:
                reserve = budget_limit + 1
                break
            count = math.ceil(math.exp(log_count))
            reserve += count * maximum_pair_cost(spacing)
            counts.append(count)
        if reserve > budget_limit:
            break
        best = Plan(terminal, tuple(counts), reserve)
    return best


def contrasts(tag: int, outcome: int) -> tuple[int, ...]:
    return tuple(5 * outcome * (int(tag == index + 1) - int(tag == index)) for index in range(4))


def pair_scores(tag: int, outcome: int, tag_prime: int, outcome_prime: int) -> tuple[int, int]:
    values = contrasts(tag, outcome)
    other = contrasts(tag_prime, outcome_prime)
    s = values[1] * other[1] + values[2] * other[2]
    r = values[1] * (other[0] + other[2]) + values[2] * (other[1] + other[3])
    return s, r


def _distance_to_pi_multiple(phase: float) -> float:
    return abs(math.remainder(phase, math.pi))


def select_spacing(level: int, bracket: tuple[float, float]) -> int:
    scale = 1 << level
    midpoint = sum(bracket) / 2
    return max((scale, scale + 1), key=lambda m: _distance_to_pi_multiple(m * midpoint))


def _project(value: float, low: float, high: float) -> float:
    return min(high, max(low, value))


def invert_cosine(
    observed_cosine: float, spacing: int, bracket: tuple[float, float]
) -> float:
    """Project a cosine estimate onto a single branch and invert on the bracket."""
    low, high = bracket
    if low == high:
        return low
    low_cos, high_cos = sorted((math.cos(spacing * low), math.cos(spacing * high)))
    clipped = _project(observed_cosine, low_cos, high_cos)
    phase = math.acos(clipped)
    branch = math.floor(spacing * ((low + high) / 2) / math.pi)
    if branch % 2:
        phase = (branch + 1) * math.pi - phase
    else:
        phase += branch * math.pi
    return _project(phase / spacing, low, high)


class _Acquisition:
    def __init__(
        self, config: Configuration, begin_block: BeginBlock, timing_rng: TimingRandomness
    ) -> None:
        self.config = config
        self.begin_block = begin_block
        self.timing_rng = timing_rng
        self.cost = 0
        self.stages: list[Stage] = []

    def collect(self, spacing: int, pairs: int, bracket: tuple[float, float]) -> float:
        if 4 * spacing > self.config.depth:
            raise RuntimeError("planned spacing exceeds maximum depth")
        if pairs * maximum_pair_cost(spacing) > self.config.budget - self.cost:
            raise RuntimeError("planned pairs exceed the remaining hard budget")
        if pairs <= 0:
            return sum(bracket) / 2

        cost_before = self.cost
        s_sum = r_sum = 0
        for _ in range(pairs):
            shot = self.begin_block()
            # The source commits its latent triple before either private draw.
            first = self.timing_rng.randrange(5)
            second = self.timing_rng.randrange(5)
            y = shot(first * spacing)
            y_prime = shot(second * spacing)
            if y not in (-1, 1) or y_prime not in (-1, 1):
                raise ValueError("the source must return shots in {-1, +1}")
            s, r = pair_scores(first, y, second, y_prime)
            s_sum += s
            r_sum += r
            self.cost += 2 + (first + second) * spacing

        denominator = max(s_sum / pairs, self.config.denominator_floor / 2)
        angle = invert_cosine(r_sum / pairs / (2 * denominator), spacing, bracket)
        self.stages.append(Stage(spacing, pairs, self.cost - cost_before, angle, bracket))
        return angle


def _narrow(
    bracket: tuple[float, float], angle: float, radius: float
) -> tuple[float, float]:
    return max(bracket[0], angle - radius), min(bracket[1], angle + radius)


def estimate(
    config: Configuration,
    begin_block: BeginBlock,
    *,
    timing_rng: TimingRandomness | None = None,
    demo_pairs_per_log: float | None = None,
) -> Estimate:
    """Estimate the angle using a sealed block callback and a hard total budget.

    Each callback first commits the block and returns its destructive shot
    interface. That interface receives exactly two depths. Device use should
    keep the timing generator private from the source and from its controller.
    """
    plan = make_plan(config, demo_pairs_per_log=demo_pairs_per_log)
    source = _Acquisition(
        config, begin_block, timing_rng if timing_rng is not None else random.SystemRandom()
    )
    bracket = config.delta, math.pi - config.delta
    if config.denominator_floor / 2 == 0:
        return Estimate(sum(bracket) / 2, 0, 0, ())
    if plan.terminal_level is None:
        spacing = 1
    else:
        angle = source.collect(1, plan.coarse_pairs[0], bracket)
        bracket = _narrow(bracket, angle, config.delta / 16)
        for level, pairs in enumerate(plan.coarse_pairs[1:]):
            spacing = select_spacing(level, bracket)
            angle = source.collect(spacing, pairs, bracket)
            bracket = _narrow(bracket, angle, math.ldexp(config.delta / 32, -level))
        spacing = select_spacing(plan.terminal_level, bracket)

    terminal_pairs = (config.budget - source.cost) // maximum_pair_cost(spacing)
    angle = source.collect(spacing, terminal_pairs, bracket)
    shots = 2 * sum(stage.pairs for stage in source.stages)
    return Estimate(angle, source.cost, shots, tuple(source.stages))


class SyntheticSource:
    """Causal, reproducible synthetic source. The timing RNG is kept separate."""

    def __init__(self, angle: float, visibility: float, seed: int) -> None:
        self.angle = angle
        self.visibility = visibility
        self._rng = random.Random(seed)
        self._last = 1
        self.cost = 0
        self.shots = 0
        self.maximum_depth = 0

    def begin_block(self) -> Shot:
        amplitude = self.visibility + (1 - self.visibility) * self._rng.random() / 2
        offset = (1 - amplitude) * self._rng.uniform(-1, 1) * self._last
        phase = self._rng.uniform(-math.pi, math.pi) + 0.6 * self._last
        used = 0

        def shot(depth: int) -> int:
            nonlocal used
            if used >= 2:
                raise RuntimeError("stability block used more than twice")
            used += 1
            self.cost += 1 + depth
            self.shots += 1
            self.maximum_depth = max(self.maximum_depth, depth)
            mean = offset + amplitude * math.cos(depth * self.angle + phase)
            self._last = 1 if self._rng.random() < (1 + mean) / 2 else -1
            return self._last

        return shot


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--angle", type=float, default=1.55)
    parser.add_argument("--budget", type=int, default=1500000)
    parser.add_argument("--depth", type=int, default=48)
    parser.add_argument("--visibility", type=float, default=0.95)
    parser.add_argument("--delta", type=float, default=1.35)
    parser.add_argument("--seed", type=int, default=19)
    parser.add_argument("--proof-schedule", action="store_true")
    parser.add_argument("--plan-only", action="store_true", help="print coarse reservations without using a source")
    parser.add_argument("--demo-pairs-per-log", type=float, default=1200)
    args = parser.parse_args()
    config = Configuration(args.budget, args.depth, args.visibility, args.delta)
    demo_pairs = None if args.proof_schedule else args.demo_pairs_per_log
    schedule_name = "proof" if demo_pairs is None else "empirical demo"
    if args.plan_only:
        print(json.dumps({
            "schedule": schedule_name,
            "configuration": asdict(config),
            "plan": asdict(make_plan(config, demo_pairs_per_log=demo_pairs)),
        }, indent=2))
        return
    if not config.delta <= args.angle <= math.pi - config.delta:
        parser.error("synthetic angle must lie in [delta, pi-delta]")

    synthetic = SyntheticSource(args.angle, config.visibility, args.seed)
    result = estimate(
        config, synthetic.begin_block, timing_rng=random.Random(args.seed + 1),
        demo_pairs_per_log=demo_pairs,
    )
    print(json.dumps({
        "schedule": schedule_name,
        "configuration": asdict(config),
        "true_angle": args.angle,
        "absolute_error": abs(args.angle - result.angle),
        "estimate": asdict(result),
    }, indent=2))


if __name__ == "__main__":
    main()
