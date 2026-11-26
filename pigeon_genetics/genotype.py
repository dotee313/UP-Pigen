"""Genotype representation, parsing, and access."""
from __future__ import annotations

from typing import Dict, List, Tuple

from .constants import Sex, Zygosity
from .genes import LOCI, get_locus


class Genotype:
    """A pigeon genotype: a mapping of locus symbol -> tuple of alleles.

    Sex-linked loci carry one allele in females (ZW) and two in males (ZZ).
    Autosomal loci always carry two alleles.
    """

    def __init__(self, sex: Sex, alleles: Dict[str, Tuple[str, ...]]):
        self.sex = sex
        self._alleles: Dict[str, Tuple[str, ...]] = {}
        self._validate_and_store(alleles)

    # ------------------------------------------------------------------
    # construction
    # ------------------------------------------------------------------
    def _validate_and_store(self, alleles: Dict[str, Tuple[str, ...]]) -> None:
        for locus_symbol, copies in alleles.items():
            locus = get_locus(locus_symbol)
            copies = tuple(copies)

            if len(copies) == 0:
                raise ValueError(f"No alleles given for locus {locus_symbol}")

            if locus.sex_linked:
                if self.sex is Sex.MALE and len(copies) != 2:
                    raise ValueError(
                        f"Male (ZZ) needs exactly two alleles at sex-linked "
                        f"locus {locus_symbol}, got {len(copies)}"
                    )
                if self.sex is Sex.FEMALE and len(copies) != 1:
                    raise ValueError(
                        f"Female (ZW) needs exactly one allele at sex-linked "
                        f"locus {locus_symbol}, got {len(copies)}"
                    )
            else:
                if len(copies) != 2:
                    raise ValueError(
                        f"Autosomal locus {locus_symbol} needs two alleles, "
                        f"got {len(copies)}"
                    )

            for a in copies:
                locus.get(a)

            self._alleles[locus_symbol] = copies

    @classmethod
    def from_string(cls, notation: str, sex: Sex = Sex.MALE) -> Genotype:
        """Parse a genotype from a compact string.

        Format: "Locus:allele/allele, Locus:allele, ..."
        """
        alleles: Dict[str, Tuple[str, ...]] = {}
        for chunk in notation.split(","):
            chunk = chunk.strip()
            if not chunk:
                continue
            if ":" not in chunk:
                raise ValueError(f"Bad locus chunk: {chunk!r}")
            locus_sym, allele_part = chunk.split(":", 1)
            locus_sym = locus_sym.strip()
            parts = tuple(a.strip() for a in allele_part.split("/") if a.strip())
            alleles[locus_sym] = parts
        return cls(sex=sex, alleles=alleles)

    @classmethod
    def wild_type(cls, sex: Sex = Sex.MALE) -> Genotype:
        """Build a fully wild-type genotype for the given sex."""
        alleles: Dict[str, Tuple[str, ...]] = {}
        for symbol, locus in LOCI.items():
            if locus.sex_linked:
                copies = 2 if sex is Sex.MALE else 1
                alleles[symbol] = tuple([locus.wild_type.symbol] * copies)
            else:
                alleles[symbol] = (locus.wild_type.symbol, locus.wild_type.symbol)
        return cls(sex=sex, alleles=alleles)

    # ------------------------------------------------------------------
    # access
    # ------------------------------------------------------------------
    @property
    def alleles(self) -> Dict[str, Tuple[str, ...]]:
        return dict(self._alleles)

    def get(self, locus_symbol: str) -> Tuple[str, ...]:
        return self._alleles.get(locus_symbol, ())

    def zygosity(self, locus_symbol: str) -> Zygosity:
        copies = self._alleles.get(locus_symbol, ())
        if not copies:
            return Zygosity.UNKNOWN
        if len(copies) == 1:
            return Zygosity.HEMIZYGOUS
        return Zygosity.HOMOZYGOUS if copies[0] == copies[1] else Zygosity.HETEROZYGOUS

    def expressed_allele(self, locus_symbol: str):
        """Return the allele phenotypically expressed at this locus."""
        locus = get_locus(locus_symbol)
        copies = self._alleles.get(locus_symbol, ())
        if not copies:
            return locus.wild_type
        ranked = sorted(copies, key=lambda a: -locus.get(a).dominance)
        return locus.get(ranked[0])

    def carries(self, locus_symbol: str, allele_symbol: str) -> bool:
        return allele_symbol in self._alleles.get(locus_symbol, ())

    def gametes(self, locus_symbol: str) -> List[str]:
        return list(self._alleles.get(locus_symbol, ()))

    # ------------------------------------------------------------------
    # dunder
    # ------------------------------------------------------------------
    def __repr__(self) -> str:
        parts = []
        for sym in sorted(self._alleles):
            parts.append(f"{sym}:{'/'.join(self._alleles[sym])}")
        return f"Genotype({self.sex.value}, {', '.join(parts)})"

    def __eq__(self, other) -> bool:
        if not isinstance(other, Genotype):
            return NotImplemented
        return self.sex == other.sex and self._alleles == other._alleles

    def __hash__(self) -> int:
        return hash((self.sex, tuple(sorted(self._alleles.items()))))
