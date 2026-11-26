"""Miscellaneous utilities."""
from __future__ import annotations

from typing import Dict, List

from .breeding import Offspring


def summarize_offspring(offspring: List[Offspring]) -> Dict[str, float]:
    """Group offspring by sex+genotype string, summing probabilities."""
    out: Dict[str, float] = {}
    for o in offspring:
        key = f"{o.sex.value} {o.genotype}"
        out[key] = out.get(key, 0.0) + o.probability
    return dict(sorted(out.items(), key=lambda kv: -kv[1]))


def format_probability_table(offspring: List[Offspring], limit: int = 20) -> str:
    lines = ["probability | sex    | genotype"]
    lines.append("-" * 60)
    for o in offspring[:limit]:
        lines.append(f"{o.probability * 100:9.2f}% | {o.sex.value:6s} | {o.genotype}")
    return "\n".join(lines)
