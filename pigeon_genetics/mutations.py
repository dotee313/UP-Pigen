"""Catalog of named pigeon mutations."""
from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class Mutation:
    name: str
    locus: str
    allele: str
    inheritance: str
    description: str
    breeds: tuple = ()


MUTATIONS: List[Mutation] = [
    Mutation("Ash-red", "B", "B^A", "sex-linked dominant",
             "Dominant ash-red / mealy series at the sex-linked B locus.",
             ("Carrier", "Racing Homer")),
    Mutation("Brown", "B", "b", "sex-linked recessive",
             "Recessive brown base color at the sex-linked B locus.",
             ("Brown Racing Homer",)),
    Mutation("Recessive Red", "e", "e", "autosomal recessive",
             "Epistatic recessive red; produces red/cream birds regardless of pattern.",
             ("Recessive Red", "Cream")),
    Mutation("Checker", "C", "C", "dominant over bar",
             "Checker pattern on wing shields.", ("Check Homers",)),
    Mutation("T-pattern", "C", "T", "dominant over check",
             "Dark, near-solid wing shields.", ()),
    Mutation("Barless", "C", "c", "recessive",
             "Barless wing shields.", ()),
    Mutation("Spread", "S", "S", "autosomal dominant",
             "Spread extends dark pigment over the entire plumage; produces black/self birds.",
             ("Black Homer", "Black Nun")),
    Mutation("Dilute", "D", "d", "autosomal recessive",
             "Dilutes all pigments; silver and dun varieties.",
             ("Silver", "Dun")),
    Mutation("Grizzle", "G", "G", "autosomal dominant",
             "Flecked white over the plumage; classic in racing homers.",
             ("Grizzle Racing Homer",)),
    Mutation("Pied", "P", "p", "recessive (major factor)",
             "White patches; pied is polygenic with a major recessive factor.",
             ("Baldhead", "Pied")),
    Mutation("Almond", "A", "a", "autosomal recessive",
             "Almond factor: mottled/speckled phenotype, usually with bull eyes.",
             ("Almond Tumbler",)),
    Mutation("Ice", "I", "I", "autosomal dominant",
             "Ice dilution producing pale, frosted plumage.", ("Ice Pigeon",)),
    Mutation("Milky", "M", "m", "autosomal recessive",
             "Milky dilution reducing pigment intensity.", ("Milky",)),
    Mutation("Frill", "Fr", "Fr", "autosomal dominant",
             "Curled, frilled feathers; hallmark of the Frillback breed.",
             ("Frillback",)),
    Mutation("Crest", "Cr", "Cr", "autosomal dominant",
             "Crested head; crest type varies with modifier genes.",
             ("Crested", "Shell Crest", "Peak Crest")),
    Mutation("Foot Feathering", "F", "F", "autosomal dominant",
             "Muffs and hocks on the legs.", ("Muffed", "Grouse")),
]


def find_mutation(name: str) -> Mutation:
    for m in MUTATIONS:
        if m.name.lower() == name.lower():
            return m
    raise KeyError(f"Unknown mutation: {name}")


def mutations_for_locus(locus: str) -> List[Mutation]:
    return [m for m in MUTATIONS if m.locus == locus]
