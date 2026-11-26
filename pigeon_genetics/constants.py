"""Constants and enums for pigeon genetics."""
from __future__ import annotations

from enum import Enum


class Sex(Enum):
    """Sex of a pigeon.

    Birds use ZW sex determination:
      - Males are ZZ (homogametic).
      - Females are ZW (heterogametic).

    Sex-linked genes sit on the Z chromosome. A male carries two copies
    of a sex-linked locus; a female carries one and is hemizygous.
    """
    MALE = "male"
    FEMALE = "female"

    @property
    def chromosomes(self) -> tuple:
        return ("Z", "Z") if self is Sex.MALE else ("Z", "W")

    @property
    def is_heterogametic(self) -> bool:
        return self is Sex.FEMALE


class Zygosity(Enum):
    HOMOZYGOUS = "homozygous"
    HETEROZYGOUS = "heterozygous"
    HEMIZYGOUS = "hemizygous"
    UNKNOWN = "unknown"
