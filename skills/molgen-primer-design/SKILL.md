---
name: molgen-primer-design
description: 'Design and validate PCR primers for molecular biology experiments. Use when: designing forward/reverse primers, checking Tm, GC content, primer dimers, specificity. Triggers: "primer design", "PCR primers", "melting temperature", "Tm", "GC content", "forward primer", "reverse primer", "amplicon", "primer pair".'
---

# PCR Primer Design

## When to Use
- Designing primers for standard PCR, RT-PCR, or qPCR
- Validating existing primers against design rules
- Troubleshooting PCR failures related to primer quality
- Designing primers for cloning (with restriction sites)

## Procedure
1. Ask the user for:
   - Target sequence or gene name
   - Application (standard PCR, RT-PCR, qPCR, cloning)
   - Desired amplicon size
   - Any special requirements (restriction sites, tags)
2. Apply design rules from [design rules reference](./references/design-rules.md)
3. Design forward and reverse primers
4. Validate each primer against all criteria
5. Check for primer-dimer potential
6. Recommend the primer pair with full specifications

## Output Format
- **Forward Primer**: 5'→3' sequence, length, Tm, GC%
- **Reverse Primer**: 5'→3' sequence, length, Tm, GC%
- **Amplicon Size**: Expected product length
- **Tm Difference**: Between forward and reverse (should be < 5°C)
- **Validation Checklist**: Pass/fail for each design criterion
- **Annealing Temperature**: Recommended Ta (usually Tm − 5°C)
- **Caveats**: Any potential issues (secondary structure, repeats)
