"""Gene and allele definitions for pigeon genetics.

The model follows standard pigeon-genetics literature (Sell, Hollander,
Levi, NPA standards), simplified where needed for computability.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class Allele:
    """A single allele at a locus."""
    symbol: str
    name: str
    description: str
    dominance: int          # higher = more dominant within its locus
    phenotype_hint: str = ""


@dataclass(frozen=True)
class Locus:
    """A genetic locus and its allele series."""
    symbol: str
    name: str
    alleles: Dict[str, Allele]
    sex_linked: bool = False
    description: str = ""

    def __post_init__(self):
        if not self.alleles:
            raise ValueError(f"Locus {self.symbol} has no alleles")

    def get(self, symbol: str) -> Allele:
        try:
            return self.alleles[symbol]
        except KeyError:
            raise KeyError(
                f"Unknown allele {symbol!r} at locus {self.symbol}. "
                f"Known: {sorted(self.alleles)}"
            ) from None

    def sorted_by_dominance(self) -> List[Allele]:
        return sorted(self.alleles.values(), key=lambda a: -a.dominance)

    @property
    def wild_type(self) -> Allele:
        for a in self.alleles.values():
            if a.symbol == "+" or a.symbol.endswith("+"):
                return a
        raise ValueError(
            f"Locus {self.symbol} has no '+' or '*+' allele; "
            f"explicitly mark the wild type by naming it '+' or '*+'."
        )


def _build_loci() -> Dict[str, Locus]:
    loci: Dict[str, Locus] = {}

    loci["B"] = Locus(
        symbol="B",
        name="B (sex-linked color series)",
        sex_linked=True,
        description=(
            "Sex-linked base-color series on the Z chromosome. "
            "Males carry two copies (ZZ), females one (ZW). "
            "Order of dominance: B^A > B^+ > b."
        ),
        alleles={
            "B^A": Allele("B^A", "Ash-red", "Dominant ash-red / mealy", 3,
                          "ash-red body, mealy wings in males; ash-red in females"),
            "B^+": Allele("B^+", "Blue/black (wild type)", "Wild-type blue with black bars", 2,
                          "blue-grey body with two black wing bars"),
            "b":   Allele("b", "Brown", "Recessive brown base color", 1,
                          "brown body, brown bars"),
        },
    )

    loci["C"] = Locus(
        symbol="C",
        name="Check / Bar / T-pattern",
        description="Wing-shield pattern series. T > C > + (bar) > c (barless).",
        alleles={
            "T": Allele("T", "T-pattern", "Dark, almost solid shield", 4, "dark check"),
            "C": Allele("C", "Check", "Checker pattern", 3, "checker"),
            "+": Allele("+", "Bar (wild type)", "Two black bars", 2, "bar"),
            "c": Allele("c", "Barless", "No bars", 1, "barless"),
        },
    )

    loci["S"] = Locus(
        symbol="S",
        name="Spread",
        description="Spread extends dark pigment over the whole plumage.",
        alleles={
            "S":  Allele("S",  "Spread", "Dark/black overall", 2, "self-colored / black"),
            "s+": Allele("s+", "Non-spread (wild type)", "Normal pattern visible", 1),
        },
    )

    loci["D"] = Locus(
        symbol="D",
        name="Dilute",
        description="Recessive dilution of all pigments.",
        alleles={
            "D+": Allele("D+", "Normal", "Full pigmentation", 2),
            "d":  Allele("d",  "Dilute", "Washed-out, silver/grey", 1, "silver / dun"),
        },
    )

    loci["e"] = Locus(
        symbol="e",
        name="Recessive Red",
        description="Autosomal recessive epistatic to pattern; red/cream birds.",
        alleles={
            "E+": Allele("E+", "Normal", "Normal pigmentation", 2),
            "e":  Allele("e",  "Recessive Red", "Red/cream body", 1, "recessive red / cream"),
        },
    )

    loci["G"] = Locus(
        symbol="G",
        name="Grizzle",
        description="Dominant grizzle; white flecking over the plumage.",
        alleles={
            "G":  Allele("G",  "Grizzle", "Flecked / frosted appearance", 2, "grizzle"),
            "g+": Allele("g+", "Normal", "No grizzle", 1),
        },
    )

    loci["P"] = Locus(
        symbol="P",
        name="Pied",
        description=(
            "Recessive pied (white patches). Pied in pigeons is polygenic; "
            "this locus models the major recessive factor."
        ),
        alleles={
            "P+": Allele("P+", "Normal", "No white patches", 2),
            "p":  Allele("p",  "Pied", "White patches on body/wings/head", 1, "pied"),
        },
    )

    loci["A"] = Locus(
        symbol="A",
        name="Almond",
        description="Autosomal recessive almond factor; mottled/speckled.",
        alleles={
            "A+": Allele("A+", "Normal", "No almond", 2),
            "a":  Allele("a",  "Almond", "Almond / mottled", 1, "almond"),
        },
    )

    loci["I"] = Locus(
        symbol="I",
        name="Ice",
        description="Dominant ice dilution; pale frosted plumage.",
        alleles={
            "I":  Allele("I",  "Ice", "Pale frosted plumage", 2, "ice"),
            "i+": Allele("i+", "Normal", "No ice", 1),
        },
    )

    loci["M"] = Locus(
        symbol="M",
        name="Milky",
        description="Recessive milky dilution reducing pigment intensity.",
        alleles={
            "M+": Allele("M+", "Normal", "Normal pigment", 2),
            "m":  Allele("m",  "Milky", "Milky / washed pigment", 1, "milky"),
        },
    )

    loci["Fr"] = Locus(
        symbol="Fr",
        name="Frill",
        description="Dominant frill feathering (curled feathers).",
        alleles={
            "Fr":  Allele("Fr",  "Frill", "Curled/frilled feathers", 2, "frillback"),
            "fr+": Allele("fr+", "Normal", "Normal feathering", 1),
        },
    )

    loci["Cr"] = Locus(
        symbol="Cr",
        name="Crest",
        description="Dominant crest; crest type is modifier-dependent.",
        alleles={
            "Cr":  Allele("Cr",  "Crest", "Crested head", 2, "crested"),
            "cr+": Allele("cr+", "Normal", "No crest", 1),
        },
    )

    loci["F"] = Locus(
        symbol="F",
        name="Foot Feathering",
        description="Dominant muffs and hocks.",
        alleles={
            "F":  Allele("F",  "Foot feathering", "Muffs, hocks, grouse legs", 2, "muffed"),
            "f+": Allele("f+", "Normal", "Clean legs", 1),
        },
    )

    return loci


LOCI: Dict[str, Locus] = _build_loci()


def get_locus(symbol: str) -> Locus:
    try:
        return LOCI[symbol]
    except KeyError:
        raise KeyError(
            f"Unknown locus {symbol!r}. Known loci: {sorted(LOCI)}"
        ) from None


def list_loci() -> List[str]:
    return sorted(LOCI)
