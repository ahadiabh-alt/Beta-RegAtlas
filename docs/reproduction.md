[Overview](../README.md) · [Study design](methods.md) · [Tables](data.md) · [Gallery](figures.md)

# Reproduction report

The input was a GitHub archive of commit `81a5bbb5a2a19354fb33fa29ba20cfb02c36a810`. The local run used Linux, Python 3.12.16, Matplotlib 3.10.8, NumPy 2.3.5 and pandas 2.2.3. The original nine tests passed. The six regenerated gallery PNGs and the overview matched the archived images byte for byte on this system.

## What the panel mean conceals

Each value is a β-like minus EC-like expression difference in log units, summarized across genes. Percentages use unrounded means. Omitting a gene from the score leaves the normalization denominator unchanged in this table.

| Contrast | Mean, 35 genes | Mean without *INS* | Reduction | Median without *INS* | Positive genes without *INS* |
|---|---:|---:|---:|---:|---:|
| S1 | 0.08820 | 0.03248 | 63.2% | −0.01242 | 13/34 |
| S2 | 0.09514 | 0.03324 | 65.1% | −0.00190 | 17/34 |
| Day 32 | 0.10809 | 0.01629 | 84.9% | −0.03711 | 12/34 |
| Day 39 | 0.14433 | 0.04496 | 68.9% | −0.00460 | 17/34 |

[Means](../data/Means.csv) · [Gene-level differences](../data/Contributions.csv)

In S1 and S2, two further omissions reversed both means under baseline normalization. The pairs were *FOXO1* with *IAPP* and *FOXO1* with *PAX6*. Only the first reversed all four means. The [normalization table](../data/Figure_5_source.csv) shows why the denominator matters for the first pair. Excluding *INS* counts from the denominator while keeping depth groups fixed restored positive means in S1 and S2.

## What changed after depth adjustment?

For S2, the pooled EC-like reference and ±2 kb windows, the [35 loci](../data/Matched_35.csv) split into four groups.

| Before adjustment | Agreement after | Disagreement after |
|---|---:|---:|
| Agreement | 13 | 6 |
| Disagreement | 13 | 3 |

Agreement increased from 19 to 26 loci. The net gain of seven masks changes in both directions. The comparison describes signs of group differences and cannot establish a regulatory mechanism.

## Verification boundary

The revised suite adds checks for the shared pairs, whole-cell counts, adjusted *FOXO1* directions and local Markdown paths. The [workflow](../.github/workflows/reproduce.yml) runs all 13 tests, regenerates the plots and checks export structure. Image bytes may vary across rendering environments. The workflow does not require identical bytes.

These checks begin with the supplied summaries. Raw reads, cluster assignments, sample independence and upstream normalization were outside this audit. The two time points come from one series. The 561 subsets overlap and cannot serve as independent replicates.
