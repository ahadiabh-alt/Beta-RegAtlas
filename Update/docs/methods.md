[Beta-RegAtlas](../README.md) · [Figures](figures.md) · [Data dictionary](data.md)

# Study design and interpretation

## Which populations were compared?

All RNA differences subtract the EC-like reference mean from the β-like mean. Cluster labels are specific to the study and sample.

| Group | Source | β-like group | EC-like reference | Observations in the comparison |
|---|---|---|---|---:|
| S1 | GSE199636 | C1 | C0 | 4,365 nuclei |
| S2 | GSE199636 | C2 | C0 and C4 | 3,262 nuclei |
| D32 | GSE202497 | C7 | C5 and C10 | 424 and 827 cells |
| D39 | GSE202497 | C7 | C5 and C10 | 229 and 485 cells |

S1 and S2 retained 7,917 and 5,955 nuclei across all clusters. The table gives the subsets used for the primary RNA contrasts. The whole-cell counts list β-like cells first. D32 and D39 share a differentiation time course.

## From expression to a panel difference

The upstream analysis used 35 eligible genes from the Reactome β-cell development set R-HSA-186712. For a count *x* and RNA library total *T*, the expression measure was ln(1 + 10,000 × *x* / *T*). Upstream RNA comparisons averaged group differences within RNA-depth tertiles, giving each tertile equal weight. Nuclear comparisons used common depth boundaries. The time course used day- and comparison-specific boundaries at baseline.

The panel mean is the arithmetic mean of the gene differences. The median describes the middle of that distribution. A positive value favours the β-like group. The percentage reduction is 100 × (1 − mean without *INS* / full mean). Both means use the same normalized RNA values.

### Three distinct sensitivity checks

1. **Panel membership.** Omit *INS*, then one gene or one of 561 unordered pairs among the remaining 34. Each pair leaves 32 genes. All omissions reuse the measured differences.
2. **Extreme values.** Rank the 34 differences within each comparison. Remove the same number from each tail. Trimming 16 per tail leaves the middle two values, whose mean equals the median.
3. **Normalization.** Subtract *INS* counts from the library total before normalizing retained genes. Either keep the original tertile assignments or recalculate them. These scenarios are supplied as upstream summaries.

## RNA and chromatin accessibility

S2 comparisons use the pooled reference and each EC-like cluster separately. Peak detection means that at least one counted peak overlapped a window around either endpoint of the annotated transcription start site span. Half-widths were 1 or 2 kb. ATAC differences are in percentage points.

For the matched analysis, upstream processing crossed RNA and ATAC depth tertiles to form nine strata. Both assays used identical weights proportional to the S2 stratum sizes. This differs from the RNA-only adjustment, so the RNA columns in the two analyses need not match.

Agreement requires two nonzero differences with the same sign. The main comparison uses the pooled reference and ±2 kb. A change in a small estimate can reverse its sign. The counts do not measure transcription factor binding or coupling between RNA and ATAC in individual nuclei.

## Limits of inference

These calculations measure sensitivity of an observed score. The 561 pairs are overlapping gene subsets. Neither those pairs nor the individual nuclei constitute independent differentiation experiments. Functional maturation would require direct physiological measurements. No upstream alignment, normalization or cell assignment is repeated here.
