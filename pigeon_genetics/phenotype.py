"""Phenotype calculation from genotype."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import List

from .genotype import Genotype


@dataclass
class Phenotype:
    base_color: str
    pattern: str
    spread: bool
    dilute: bool
    recessive_red: bool
    grizzle: bool
    pied: bool
    almond: bool
    ice: bool
    milky: bool
    beak_color: str
    eye_color: str
    feather_structure: List[str] = field(default_factory=list)
    modifiers: List[str] = field(default_factory=list)

    def describe(self) -> str:
        bits = [self.base_color, self.pattern]
        if self.spread: bits.append("spread")
        if self.dilute: bits.append("dilute")
        if self.recessive_red: bits.append("recessive red")
        if self.grizzle: bits.append("grizzle")
        if self.pied: bits.append("pied")
        if self.almond: bits.append("almond")
        if self.ice: bits.append("ice")
        if self.milky: bits.append("milky")
        bits.extend(self.feather_structure)
        return ", ".join(bits)

    def as_dict(self) -> dict:
        return {
            "base_color": self.base_color,
            "pattern": self.pattern,
            "spread": self.spread,
            "dilute": self.dilute,
            "recessive_red": self.recessive_red,
            "grizzle": self.grizzle,
            "pied": self.pied,
            "almond": self.almond,
            "ice": self.ice,
            "milky": self.milky,
            "beak_color": self.beak_color,
            "eye_color": self.eye_color,
            "feather_structure": list(self.feather_structure),
            "modifiers": list(self.modifiers),
        }


def _base_color(genotype: Genotype) -> str:
    return genotype.expressed_allele("B").name


def _pattern(genotype: Genotype) -> str:
    return genotype.expressed_allele("C").name


def _beak_color(genotype: Genotype) -> str:
    spread = genotype.expressed_allele("S").symbol == "S"
    dilute = genotype.expressed_allele("D").symbol == "d"
    red = genotype.expressed_allele("e").symbol == "e"
    if red:
        return "pinkish-horn"
    if dilute:
        return "light horn"
    if spread:
        return "dark horn"
    return "dark"


def _eye_color(genotype: Genotype) -> str:
    dilute = genotype.expressed_allele("D").symbol == "d"
    red = genotype.expressed_allele("e").symbol == "e"
    almond = genotype.expressed_allele("A").symbol == "a"
    if red or dilute or almond:
        return "bull (dark)"
    return "pearl"


def _feather_structure(genotype: Genotype) -> List[str]:
    out: List[str] = []
    if genotype.expressed_allele("Fr").symbol == "Fr":
        out.append("frilled")
    if genotype.expressed_allele("Cr").symbol == "Cr":
        out.append("crested")
    if genotype.expressed_allele("F").symbol == "F":
        out.append("foot-feathered")
    return out


def compute_phenotype(genotype: Genotype) -> Phenotype:
    """Compute the phenotype for a given genotype."""
    base_color = _base_color(genotype)
    pattern = _pattern(genotype)
    spread = genotype.expressed_allele("S").symbol == "S"
    dilute = genotype.expressed_allele("D").symbol == "d"
    recessive_red = genotype.expressed_allele("e").symbol == "e"
    grizzle = genotype.expressed_allele("G").symbol == "G"
    pied = genotype.expressed_allele("P").symbol == "p"
    almond = genotype.expressed_allele("A").symbol == "a"
    ice = genotype.expressed_allele("I").symbol == "I"
    milky = genotype.expressed_allele("M").symbol == "m"

    modifiers: List[str] = []
    if recessive_red:
        modifiers.append("epistatic over pattern")
        base_color = "recessive red"
        pattern = "masked"
    if spread:
        modifiers.append("dark pigment over whole plumage")
        pattern = "solid"
    if dilute:
        modifiers.append("pigment reduced")
    if ice:
        modifiers.append("frosted")
    if milky:
        modifiers.append("washed")

    return Phenotype(
        base_color=base_color,
        pattern=pattern,
        spread=spread,
        dilute=dilute,
        recessive_red=recessive_red,
        grizzle=grizzle,
        pied=pied,
        almond=almond,
        ice=ice,
        milky=milky,
        beak_color=_beak_color(genotype),
        eye_color=_eye_color(genotype),
        feather_structure=_feather_structure(genotype),
        modifiers=modifiers,
    )
