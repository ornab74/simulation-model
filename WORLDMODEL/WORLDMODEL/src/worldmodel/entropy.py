from __future__ import annotations

from dataclasses import replace
from math import cos, exp, log2, pi, sin, sqrt
import random
from typing import Iterable

from .model import Hypothesis


POLICY_TEMPERATURE = {
    "conservative": 0.55,
    "balanced": 1.0,
    "exploratory": 1.75,
}


def normalize(hypotheses: Iterable[Hypothesis]) -> list[Hypothesis]:
    items = list(hypotheses)
    total = sum(max(0.0, item.probability) for item in items)
    if not items:
        return []
    if total == 0.0:
        p = 1.0 / len(items)
        return [replace(item, probability=p) for item in items]
    return [
        replace(item, probability=max(0.0, item.probability) / total)
        for item in items
    ]


def shannon_entropy(hypotheses: Iterable[Hypothesis]) -> float:
    return -sum(
        item.probability * log2(item.probability)
        for item in normalize(hypotheses)
        if item.probability > 0.0
    )


def coherence(hypotheses: Iterable[Hypothesis]) -> float:
    items = normalize(hypotheses)
    if not items:
        return 1.0
    x = sum(sqrt(h.probability) * cos(h.phase) for h in items)
    y = sum(sqrt(h.probability) * sin(h.phase) for h in items)
    return min(1.0, sqrt(x * x + y * y) / max(1.0, sqrt(len(items))))


def retune(
    hypotheses: Iterable[Hypothesis],
    policy: str,
    seed: int,
    evidence_scores: dict[str, float] | None = None,
) -> list[Hypothesis]:
    items = list(hypotheses)
    if not items:
        return []
    temperature = POLICY_TEMPERATURE[policy]
    rng = random.Random(seed)
    evidence_scores = evidence_scores or {}
    logits: list[float] = []
    for item in items:
        prior = max(item.probability, 1e-12)
        evidence = evidence_scores.get(item.hypothesis_id, 0.0)
        bounded_jitter = rng.uniform(-0.025, 0.025) if policy == "exploratory" else 0.0
        logits.append((log2(prior) + evidence + bounded_jitter) / temperature)
    maximum = max(logits)
    weights = [exp(value - maximum) for value in logits]
    total = sum(weights)
    tuned: list[Hypothesis] = []
    for item, weight in zip(items, weights, strict=True):
        phase_delta = rng.uniform(-pi / 16.0, pi / 16.0)
        tuned.append(
            replace(
                item,
                probability=weight / total,
                phase=((item.phase + phase_delta + pi) % (2 * pi)) - pi,
            )
        )
    return tuned


def effective_branch_count(hypotheses: Iterable[Hypothesis]) -> float:
    return 2.0 ** shannon_entropy(hypotheses)

