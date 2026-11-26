"""Command-line interface for pigeon_genetics.

Usage:
    python -m pigeon_genetics cross "B:B^+/b" "B:B^+" --sex male
    python -m pigeon_genetics phenotype "B:B^+/b, C:C/+" --sex male
    python -m pigeon_genetics beak "carrier"
"""
from __future__ import annotations

import argparse
import sys

from .breeding import cross
from .constants import Sex
from .genotype import Genotype
from .phenotype import compute_phenotype
from .traits import beak_from_breed
from .utils import format_probability_table


def _parse_sex(value: str) -> Sex:
    return Sex(value.lower())


def cmd_phenotype(args: argparse.Namespace) -> None:
    g = Genotype.from_string(args.genotype, sex=_parse_sex(args.sex))
    print(g)
    print(compute_phenotype(g).describe())


def cmd_cross(args: argparse.Namespace) -> None:
    father = Genotype.from_string(args.father, sex=Sex.MALE)
    mother = Genotype.from_string(args.mother, sex=Sex.FEMALE)
    offspring = cross(father, mother)
    print(format_probability_table(offspring, limit=args.limit))


def cmd_beak(args: argparse.Namespace) -> None:
    print(beak_from_breed(args.breed).describe())


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="pigeon_genetics", description="Pigeon genetics toolkit")
    sub = parser.add_subparsers(dest="command", required=True)

    p_pheno = sub.add_parser("phenotype", help="Compute phenotype from a genotype")
    p_pheno.add_argument("genotype", help='e.g. "B:B^+/b, C:C/+"')
    p_pheno.add_argument("--sex", choices=["male", "female"], default="male")
    p_pheno.set_defaults(func=cmd_phenotype)

    p_cross = sub.add_parser("cross", help="Predict offspring")
    p_cross.add_argument("father", help='father genotype, e.g. "B:B^+/b"')
    p_cross.add_argument("mother", help='mother genotype, e.g. "B:B^+"')
    p_cross.add_argument("--limit", type=int, default=20)
    p_cross.set_defaults(func=cmd_cross)

    p_beak = sub.add_parser("beak", help="Show beak preset for a breed")
    p_beak.add_argument("breed", help='e.g. "carrier", "owl", "short faced tumbler"')
    p_beak.set_defaults(func=cmd_beak)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    args.func(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
