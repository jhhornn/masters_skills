---
name: genetics-pedigree
description: 'Analyze pedigree charts to determine inheritance patterns and calculate genetic risks. Use when: interpreting a family tree, determining autosomal dominant/recessive/X-linked inheritance, calculating carrier probability, genetic counseling scenarios. Triggers: "pedigree", "inheritance pattern", "autosomal dominant", "autosomal recessive", "X-linked", "carrier probability", "family tree genetics", "genetic risk".'
---

# Pedigree Analysis

## When to Use
- Analyzing a family pedigree to determine mode of inheritance
- Calculating carrier probabilities for family members
- Determining recurrence risk for genetic counseling
- Solving genetics problem sets involving pedigrees

## Procedure
1. Ask the user to describe or share the pedigree (affected individuals, generations, consanguinity)
2. Apply the [inheritance pattern rules](./references/inheritance-patterns.md) systematically
3. Rule out patterns using key observations:
   - Male-to-male transmission? → Rules out X-linked
   - Affected females? → Rules out X-linked recessive (unless homozygous)
   - Unaffected parents with affected child? → Suggests recessive
   - Every generation affected? → Suggests dominant
   - Only males affected? → Consider X-linked
4. Assign genotypes to all individuals where possible
5. Calculate requested probabilities using Mendelian ratios + Bayesian analysis if needed

## Output Format
- **Inheritance Pattern**: Most likely mode (with justification)
- **Evidence For**: Observations that support this pattern
- **Evidence Against Other Patterns**: Why alternatives were ruled out
- **Genotypes**: Assigned to each individual (use standard notation)
- **Probability Calculations**: Step-by-step with Punnett squares or Bayesian tables
- **Recurrence Risk**: For the specific question asked
