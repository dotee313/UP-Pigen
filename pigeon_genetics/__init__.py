"""pigeon_genetics — a Python library for pigeon genetics.

Public API:
    Genotype, Phenotype, compute_phenotype, cross,
    LOCI, MUTATIONS, BeakModel, ...
"""
from .breeding import Offspring, cross, punnett_square
from .constants import Sex, Zygosity
from .genes import LOCI, Allele, Locus, get_locus, list_loci
from .genotype import Genotype
from .mutations import MUTATIONS, Mutation, find_mutation, mutations_for_locus
from .phenotype import Phenotype, compute_phenotype
from .traits import BREED_BEAK_PRESETS, BeakModel, beak_from_breed
from .utils import format_probability_table, summarize_offspring
from .validation import validate

__version__ = "0.1.0"

__all__ = [
    "BREED_BEAK_PRESETS",
    "LOCI",
    "MUTATIONS",
    "Allele",
    "BeakModel",
    "Genotype",
    "Locus",
    "Mutation",
    "Offspring",
    "Phenotype",
    "Sex",
    "Zygosity",
    "__version__",
    "beak_from_breed",
    "cli_main",
    "compute_phenotype",
    "cross",
    "find_mutation",
    "format_probability_table",
    "get_locus",
    "list_loci",
    "mutations_for_locus",
    "punnett_square",
    "summarize_offspring",
    "validate",
]


def __getattr__(name: str):
    """Export the CLI entry point lazily to keep `python -m` clean."""
    if name == "cli_main":
        from .__main__ import main

        return main
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
