"""Breeding prediction using Punnett-square logic."""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from typing import Dict, List, Tuple

from .constants import Sex
from .genes import LOCI, get_locus
from .genotype import Genotype


@dataclass
class Offspring:
    sex: Sex
    genotype: Genotype
    probability: float


def _all_loci() -> List[str]:
    return sorted(LOCI)


def _dominance_sort(locus_symbol: str, alleles: Tuple[str, ...]) -> Tuple[str, ...]:
    """Sort alleles within a pair by dominance (dominant first).

    Alleles that are not registered at the given locus keep their original
    order, so the helper also works for generic Punnett-square callers.
    """
    try:
        locus = get_locus(locus_symbol)
    except KeyError:
        return alleles

    def rank(allele: str) -> float:
        try:
            return -locus.get(allele).dominance
        except KeyError:
            return 0.0

    return tuple(sorted(alleles, key=rank))


def punnett_square(
    father_alleles: Tuple[str, ...],
    mother_alleles: Tuple[str, ...],
    locus_symbol: str = "B",
) -> List[List[Tuple[str, ...]]]:
    """Return a 2D grid of offspring genotypes for a single locus.

    `locus_symbol` is used to order alleles by dominance so that the
    dominant allele appears first in each offspring pair.
    """
    grid: List[List[Tuple[str, ...]]] = []
    for fa in father_alleles:
        row: List[Tuple[str, ...]] = []
        for ma in mother_alleles:
            row.append(_dominance_sort(locus_symbol, (fa, ma)))
        grid.append(row)
    return grid


def cross(father: Genotype, mother: Genotype) -> List[Offspring]:
    """Cross two pigeons and return all possible offspring with probabilities.

    `father` must be male and `mother` must be female. Sex-linked loci
    are inherited correctly (ZZ vs ZW). Sex ratio is 1:1.
    """
    if father.sex is not Sex.MALE:
        raise ValueError("father must be male")
    if mother.sex is not Sex.FEMALE:
        raise ValueError("mother must be female")

    loci = _all_loci()
    sex_linked_syms = [s for s in loci if get_locus(s).sex_linked]
    autosomal_syms = [s for s in loci if not get_locus(s).sex_linked]

    # --- autosomal loci: independent per-locus distributions ---
    per_locus: Dict[str, Dict[Tuple[str, ...], float]] = {}
    for sym in autosomal_syms:
        locus = get_locus(sym)
        f_copies = father.get(sym) or (locus.wild_type.symbol,) * 2
        m_copies = mother.get(sym) or (locus.wild_type.symbol,) * 2
        outcomes: Dict[Tuple[str, ...], float] = defaultdict(float)
        for fa in f_copies:
            for ma in m_copies:
                key = _dominance_sort(sym, (fa, ma))
                outcomes[key] += 1 / (len(f_copies) * len(m_copies))
        per_locus[sym] = dict(outcomes)

    # --- combine autosomal loci ---
    combined_auto: List[Tuple[Dict[str, Tuple[str, ...]], float]] = [({}, 1.0)]
    for sym in autosomal_syms:
        new_combined = []
        for genos, prob in combined_auto:
            for geno, p in per_locus[sym].items():
                d = dict(genos)
                d[sym] = geno
                new_combined.append((d, prob * p))
        combined_auto = new_combined

    # --- sex-linked loci + sex assignment ---
    def sex_linked_outcomes() -> List[Tuple[Sex, Dict[str, Tuple[str, ...]], float]]:
        results: List[Tuple[Sex, Dict[str, Tuple[str, ...]], float]] = []
        for sex in (Sex.MALE, Sex.FEMALE):
            sex_prob = 0.5
            per_locus_sex: Dict[str, Dict[Tuple[str, ...], float]] = {}
            for sym in sex_linked_syms:
                locus = get_locus(sym)
                f_copies = father.get(sym) or (locus.wild_type.symbol, locus.wild_type.symbol)
                m_copies = mother.get(sym) or (locus.wild_type.symbol,)
                outcomes: Dict[Tuple[str, ...], float] = defaultdict(float)
                if sex is Sex.MALE:
                    for fa in f_copies:
                        for ma in m_copies:
                            key = _dominance_sort(sym, (fa, ma))
                            outcomes[key] += 1 / (len(f_copies) * len(m_copies))
                else:
                    for fa in f_copies:
                        outcomes[(fa,)] += 1 / len(f_copies)
                per_locus_sex[sym] = dict(outcomes)

            combined: List[Tuple[Dict[str, Tuple[str, ...]], float]] = [({}, 1.0)]
            for sym in sex_linked_syms:
                new_combined = []
                for genos, prob in combined:
                    for geno, p in per_locus_sex[sym].items():
                        d = dict(genos)
                        d[sym] = geno
                        new_combined.append((d, prob * p))
                combined = new_combined

            for genos, prob in combined:
                results.append((sex, genos, sex_prob * prob))
        return results

    sex_linked_results = sex_linked_outcomes()

    # --- combine everything ---
    merged: Dict[Tuple[Sex, str], Offspring] = {}
    for (sex, sl_genos, sl_prob) in sex_linked_results:
        for (auto_genos, auto_prob) in combined_auto:
            full: Dict[str, Tuple[str, ...]] = {}
            full.update(auto_genos)
            full.update(sl_genos)
            offspring = Genotype(sex=sex, alleles=full)
            merge_key = (sex, repr(offspring))
            p = sl_prob * auto_prob
            if merge_key in merged:
                merged[merge_key].probability += p
            else:
                merged[merge_key] = Offspring(sex=sex, genotype=offspring, probability=p)

    return sorted(merged.values(), key=lambda o: -o.probability)
