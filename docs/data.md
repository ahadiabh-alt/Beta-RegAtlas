[Beta-RegAtlas](../README.md) · [Study design](methods.md) · [Figure gallery](figures.md)

# Data dictionary

The eight CSV files contain aggregate results. S1 and S2 are nuclear samples. D32 and D39 are whole-cell observations. Unless indicated, values are β-like minus EC-like differences in mean log-normalized RNA. Unnamed first columns contain row identifiers.

| Input | Unit of observation | Fields and interpretation |
|---|---|---|
| [Contributions](../data/Contributions.csv) | 34 genes | One row per gene remaining after *INS* exclusion. S1, S2, D32 and D39 are the four contrasts. |
| [Means](../data/Means.csv) | 4 comparisons | All genes uses 35. Without INS uses 34. Trimmed mean removes three per tail from 34. Median uses 34. Without three excludes *INS*, *FOXO1* and *IAPP*. |
| [Omit_2](../data/Omit_2.csv) | 561 gene pairs | The first column gives the two genes removed after *INS*. Each value averages 32 remaining differences. |
| [Trimming](../data/Trimming.csv) | 17 trim levels | removed_each_tail runs from 0 to 16. Each mean uses 34 − 2 × level genes. |
| [Summary](../data/Summary.csv) | 12 time-course contrasts | Day × reference × adjustment. beta_n and ec_n are cell counts. full and no_INS are means. Other columns give the median, count of positives, minimum after one more omission and number of negative pair means. |
| [After_INS_one_more](../data/After_INS_one_more.csv) | 34 omissions | Omit the named gene after *INS* and average the remaining 33 differences against the pooled reference on each day. |
| [Figure_5_source](../data/Figure_5_source.csv) | 4 comparisons | The original filename supplies **Figure 6**. The two header rows identify the omitted genes and scenario. Read with pandas using `header=[0, 1], index_col=0`. |
| [Matched_35](../data/Matched_35.csv) | 210 matched observations | 35 genes × 3 references × 2 window widths. Each key combines gene, comparator and window_bp. peak_n counts overlapping peaks. RNA_raw and ATAC_raw_pp are unadjusted. RNA_joint and ATAC_joint_pp share depth weights. |

## Normalization scenarios

- **baseline** uses all RNA counts in the denominator.
- **minus_fixed** removes *INS* from the denominator and keeps the original depth groups.
- **minus_rebin** removes *INS* and recalculates depth groups.
- **common** uses common depth boundaries across reference choices.
- **rank** records signed within-gene rank effects on a scale from −1 to 1.

The last two scenarios are retained for provenance. Figure 6 plots the first three. The source studies and their accession records are linked in the [project overview](../README.md).
