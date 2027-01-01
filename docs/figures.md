[Beta-RegAtlas](../README.md) · [Study design](methods.md) · [Data dictionary](data.md)

# Figure gallery

The six plots follow the original study numbering. Select a plot to view its full-resolution PNG. All figures use [the same plotting script](../plots.py).

## Figure 3 · Gene contributions

Two pairs reversed the mean in both samples after *INS* exclusion. Both contained *FOXO1*.

[![Each point represents one gene or one omitted pair. Orange highlights the two shared reversals.](../gallery/Figure_3.png)](../gallery/Figure_3.png)

Each point represents one gene or one omitted pair. Orange highlights the two shared reversals.

**Input tables** · [Contributions](../data/Contributions.csv) · [Omit_2](../data/Omit_2.csv)

## Figure 4 · Whole-cell time course

After *INS* exclusion, *IAPP* had the largest positive difference on both days. Omitting it reduced the pooled means to −0.0424 and −0.0272.

[![Panel a compares the pooled and separate references. Panel b compares days after further exclusions.](../gallery/Figure_4.png)](../gallery/Figure_4.png)

Panel a compares the pooled and separate references. Panel b compares days after further exclusions.

**Input tables** · [Summary](../data/Summary.csv) · [After_INS_one_more](../data/After_INS_one_more.csv) · [Contributions](../data/Contributions.csv)

## Figure 5 · Sensitivity to extreme values

Trimming three genes from each tail left means of −0.00065 in S1 and +0.00242 in S2. Both time-course means became negative.

[![The lines follow successive symmetric trims, from zero to six genes per tail.](../gallery/Figure_5.png)](../gallery/Figure_5.png)

The lines follow successive symmetric trims, from zero to six genes per tail.

**Input tables** · [Means](../data/Means.csv) · [Contributions](../data/Contributions.csv) · [Trimming](../data/Trimming.csv)

## Figure 6 · Normalization and panel membership

With three genes omitted, changing the denominator alone shifted S1 from −0.0044 to +0.0038 and S2 from −0.0021 to +0.0058.

[![Each panel compares all-RNA normalization with fixed and recalculated tertiles after INS removal.](../gallery/Figure_6.png)](../gallery/Figure_6.png)

Each panel compares all-RNA normalization with fixed and recalculated tertiles after INS removal.

**Input tables** · [Figure_5_source](../data/Figure_5_source.csv)

## Figure 7 · Reference-dependent differences

At *NKX6-1*, β-like nuclei had lower RNA and local peak detection than C0 but higher values than C4. At *FOXO1*, RNA and accessibility differed in opposite directions against both references.

[![The heatmap compares C2 with pooled EC-like nuclei, C0 and C4. The printed values retain differences beyond the colour limits.](../gallery/Figure_7.png)](../gallery/Figure_7.png)

The heatmap compares C2 with pooled EC-like nuclei, C0 and C4. The printed values retain differences beyond the colour limits.

**Input tables** · [Matched_35](../data/Matched_35.csv)

## Figure 8 · RNA and ATAC agreement

For the pooled reference at ±2 kb, 13 genes agreed throughout adjustment, 13 gained agreement, six lost agreement and three disagreed throughout.

[![The first panel compares means and medians. The second classifies all 35 loci by agreement before and after adjustment.](../gallery/Figure_8.png)](../gallery/Figure_8.png)

The first panel compares means and medians. The second classifies all 35 loci by agreement before and after adjustment.

**Input tables** · [Contributions](../data/Contributions.csv) · [Matched_35](../data/Matched_35.csv)
