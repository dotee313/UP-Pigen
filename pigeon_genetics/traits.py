"""Polygenic trait models (beak) and breed presets."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


@dataclass
class BeakModel:
    """Additive polygenic model for beak length and width.

    Score 0 ~ wild-type racing homer.
    Positive = longer/wider (Carrier, Pouter).
    Negative = shorter/narrower (Short-Faced Tumbler, Owl).
    """
    length_score: float = 0.0
    width_score: float = 0.0

    def length_class(self) -> str:
        s = self.length_score
        if s <= -2.0: return "very short"
        if s <= -1.0: return "short"
        if s < 1.0:  return "medium"
        if s < 2.0:  return "long"
        return "very long"

    def width_class(self) -> str:
        s = self.width_score
        if s <= -1.0: return "narrow"
        if s < 1.0:  return "medium"
        return "broad"

    def describe(self) -> str:
        return f"{self.length_class()} / {self.width_class()} beak"


BREED_BEAK_PRESETS: Dict[str, BeakModel] = {
    "racing_homer":          BeakModel(0.0, 0.0),
    "carrier":               BeakModel(2.0, 1.5),
    "short_faced_tumbler":   BeakModel(-2.5, -0.5),
    "owl":                   BeakModel(-1.5, 0.5),
    "frillback":             BeakModel(0.0, 0.0),
    "pouter":                BeakModel(1.0, 0.5),
    "archangel":             BeakModel(0.5, 0.0),
    "jacobin":               BeakModel(0.0, 0.0),
}


def beak_from_breed(breed: str) -> BeakModel:
    key = breed.lower().replace(" ", "_").replace("-", "_")
    if key not in BREED_BEAK_PRESETS:
        raise KeyError(
            f"Unknown breed preset: {breed}. Known: {sorted(BREED_BEAK_PRESETS)}"
        )
    return BREED_BEAK_PRESETS[key]
