"""Genotype validation helpers."""
from __future__ import annotations

from typing import List

from .constants import Sex
from .genes import LOCI
from .genotype import Genotype


def validate(genotype: Genotype) -> List[str]:
    """Return a list of warning strings; empty means fully valid."""
    warnings: List[str] = []
    for sym, locus in LOCI.items():
        copies = genotype.get(sym)
        if not copies:
            warnings.append(f"missing locus {sym} (defaults to wild type)")
            continue
        for a in copies:
            if a not in locus.alleles:
                warnings.append(f"locus {sym}: unknown allele {a!r}")
        if locus.sex_linked:
            expected = 2 if genotype.sex is Sex.MALE else 1
            if len(copies) != expected:
                warnings.append(
                    f"locus {sym} sex-linked: expected {expected} copies, "
                    f"got {len(copies)}"
                )
        else:
            if len(copies) != 2:
                warnings.append(
                    f"locus {sym} autosomal: expected 2 copies, got {len(copies)}"
                )
    return warnings
