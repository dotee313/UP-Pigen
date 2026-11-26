"""Basic usage demo for pigeon_genetics."""
from pigeon_genetics import (
    Genotype,
    Sex,
    beak_from_breed,
    compute_phenotype,
    cross,
    format_probability_table,
)


def main() -> None:
    print("=== Phenotype demo ===")
    father = Genotype.from_string("B:B^+/b, C:C/+, D:D+/d", Sex.MALE)
    print("Father:", father)
    print("Phenotype:", compute_phenotype(father).describe())

    print("\n=== Breeding demo ===")
    mother = Genotype.from_string("B:B^+, C:C/C", Sex.FEMALE)
    print("Mother:", mother)
    offspring = cross(father, mother)
    print(format_probability_table(offspring, limit=10))

    print("\n=== Beak preset demo ===")
    for breed in ("racing homer", "carrier", "short faced tumbler", "owl"):
        print(f"{breed}: {beak_from_breed(breed).describe()}")


if __name__ == "__main__":
    main()
