# pigeon-genetics

A Python library for modelling pigeon (*Columba livia*) genetics: loci, alleles, mutations, phenotype calculation, and breeding prediction.

## Install

From source (until published on PyPI):

```bash
git clone https://github.com/dotee313/UP-Pigen.git
cd UP-Pigen
pip install -e ".[dev]"
```

Once published, pip install pigeon-genetics will work.

What it models

· Sex-linked B series (ash-red, blue/black, brown) on the Z chromosome. Males are ZZ, females ZW — hemizygous.
· Autosomal loci: check/bar/T-pattern (C), spread (S), dilute (D), recessive red (e), grizzle (G), pied (P), almond (A), ice (I), milky (M).
· Structural genes: frill (Fr), crest (Cr), foot feathering (F).
· Polygenic beak model with breed presets (Carrier, Short-Faced Tumbler, Owl, Pouter, etc.).
· Phenotype calculation from any genotype.
· Breeding prediction with proper sex-linked inheritance and sex ratio.

The model follows the standard literature (Sell, Hollander, Levi, NPA standards), simplified where necessary for computability.

Quick start

```python
from pigeon_genetics import Genotype, Sex, compute_phenotype, cross, format_probability_table

# A blue-bar male carrying brown
father = Genotype.from_string("B:B^+/b, C:+/+, D:D+/d", Sex.MALE)
mother = Genotype.from_string("B:B^+, C:C/+", Sex.FEMALE)

print(compute_phenotype(father).describe())
# Blue/black (wild type), Bar (wild type)

offspring = cross(father, mother)
print(format_probability_table(offspring))
```

API

Genotype

· Genotype.from_string(notation, sex) — parse compact notation
· Genotype.wild_type(sex) — fully wild-type bird
· .get(locus) — alleles at a locus
· .expressed_allele(locus) — the phenotypically expressed allele
· .zygosity(locus) — homozygous / heterozygous / hemizygous
· .carries(locus, allele) — carrier check

Phenotype

· compute_phenotype(genotype) — returns a Phenotype
· .describe() — human-readable summary
· .as_dict() — structured output

cross(father, mother)

Returns a list of Offspring(sex, genotype, probability), sorted by probability.

Mutations

· MUTATIONS — catalog of named mutations
· find_mutation(name) — lookup by name
· mutations_for_locus(symbol) — all mutations at a locus

Beak

· BREED_BEAK_PRESETS — dict of breed → BeakModel
· beak_from_breed(name) — fetch preset

Notation

