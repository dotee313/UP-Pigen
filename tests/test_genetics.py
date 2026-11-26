"""Unit tests for pigeon_genetics."""
import pytest

from pigeon_genetics import (
    Genotype,
    Sex,
    beak_from_breed,
    compute_phenotype,
    cross,
    find_mutation,
    punnett_square,
    validate,
)


def test_wild_type_male():
    g = Genotype.wild_type(Sex.MALE)
    assert g.get("B") == ("B^+", "B^+")
    assert g.get("C") == ("+", "+")


def test_wild_type_female_is_hemizygous():
    g = Genotype.wild_type(Sex.FEMALE)
    assert g.get("B") == ("B^+",)


def test_parse_and_repr():
    g = Genotype.from_string("B:B^+/b, C:C/+", Sex.MALE)
    assert g.get("B") == ("B^+", "b")
    assert g.get("C") == ("C", "+")
    assert "B:B^+/b" in repr(g)


def test_female_sex_linked_rejects_two_alleles():
    with pytest.raises(ValueError):
        Genotype.from_string("B:B^+/b", Sex.FEMALE)


def test_blue_bar_phenotype():
    g = Genotype.wild_type(Sex.MALE)
    p = compute_phenotype(g)
    assert "Blue" in p.base_color
    assert "Bar" in p.pattern


def test_recessive_red_masks_pattern():
    g = Genotype.from_string("e:e/e", Sex.MALE)
    p = compute_phenotype(g)
    assert p.recessive_red is True
    assert p.pattern == "masked"


def test_cross_probabilities_sum_to_one():
    father = Genotype.from_string("B:B^+/b", Sex.MALE)
    mother = Genotype.from_string("B:B^+", Sex.FEMALE)
    off = cross(father, mother)
    total = sum(o.probability for o in off)
    assert abs(total - 1.0) < 1e-9


def test_cross_sex_linked_ratios():
    # Father blue/brown, mother blue.
    # Male offspring: 50% blue/blue, 50% blue/brown
    # Female offspring: 50% blue, 50% brown
    father = Genotype.from_string("B:B^+/b", Sex.MALE)
    mother = Genotype.from_string("B:B^+", Sex.FEMALE)
    off = cross(father, mother)
    females = [o for o in off if o.sex is Sex.FEMALE]
    brown_females = [
        o for o in females if o.genotype.get("B") == ("b",)
    ]
    assert brown_females
    assert abs(sum(o.probability for o in brown_females) - 0.25) < 1e-9


def test_punnett_square_shape():
    grid = punnett_square(("A", "a"), ("A", "a"))
    assert len(grid) == 2
    assert len(grid[0]) == 2


def test_punnett_square_uses_dominance_order():
    grid = punnett_square(("b",), ("B^+",), locus_symbol="B")
    assert grid == [[("B^+", "b")]]


def test_validate_warns_on_missing():
    g = Genotype.from_string("B:B^+", Sex.FEMALE)
    warnings = validate(g)
    assert any("missing locus" in w for w in warnings)


def test_mutation_lookup():
    m = find_mutation("ash-red")
    assert m.locus == "B"
    assert m.allele == "B^A"


def test_beak_preset():
    b = beak_from_breed("carrier")
    assert b.length_class() in ("long", "very long")
    sft = beak_from_breed("short faced tumbler")
    assert sft.length_class() in ("short", "very short")
