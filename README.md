# Beta-RegAtlas

**How much does a single transcript influence a β-cell development score?**

In two human stem cell-derived islet samples, removing *INS* from a 35-gene panel reduced the mean expression difference between β-like and enterochromaffin-like cells by **63.2% and 65.1%**. The remaining genes tell a more complicated story. The mean was positive in both samples, yet the median was negative.

![Figure 8. The mean and median have opposite signs in all four comparisons. Stacked bars show changes in RNA and ATAC agreement.](gallery/Figure_8.png)

**Figure 8 · Expression and chromatin accessibility.** In sample S2, RNA abundance and local peak detection differed in the same direction at 19 of 35 loci before depth adjustment and 26 afterwards (pooled reference, ±2 kb). Thirteen loci gained agreement and six lost it.

## Explore the evidence

The six figures retain their numbering from the larger project. The [Python script](plots.py) starts with eight [derived tables](data/). It reproduces these figures and checks the numerical summaries.

<details>
<summary>Figure 3 · Which genes influence the mean?</summary>

After *INS* exclusion, removing either *FOXO1* and *IAPP* or *FOXO1* and *PAX6* reversed the mean in both samples.

[![Gene differences in S1 and S2 alongside all 561 paired omissions](gallery/Figure_3.png)](gallery/Figure_3.png)

</details>

<details>
<summary>Figure 4 · Does the same pattern occur in whole cells?</summary>

Removing *IAPP* after *INS* reversed the pooled mean on days 32 and 39. Both days come from one differentiation time course.

[![Mean expression differences by day and reference cluster](gallery/Figure_4.png)](gallery/Figure_4.png)

</details>

<details>
<summary>Figure 5 · How much do extreme values matter?</summary>

Removing the three largest and three smallest differences left both islet sample means close to zero.

[![Four comparisons after gene omission and symmetric trimming](gallery/Figure_5.png)](gallery/Figure_5.png)

</details>

<details>
<summary>Figure 6 · Does normalization affect the conclusion?</summary>

After omitting *INS*, *IAPP* and *FOXO1* from the score, removing *INS* counts from the normalization total changed both islet sample means from negative to positive.

[![Three normalization strategies for each gene panel](gallery/Figure_6.png)](gallery/Figure_6.png)

</details>

<details>
<summary>Figure 7 · Which loci depend on the reference population?</summary>

At *NKX6-1*, RNA and accessibility differences were negative against C0 and positive against C4. Click the heatmap to inspect individual values.

[![Heatmap of 35 genes across three reference choices and two ATAC windows](gallery/Figure_7.png)](gallery/Figure_7.png)

</details>

## Reproduce the six figures

Run the following commands in the folder containing this README on macOS or Linux. Use Python 3.12 with a fresh virtual environment.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python plots.py
```

The script reads eight aggregate CSV tables from `data/` and writes PNG, SVG, PDF and preview files to `Figures/`. A new run overwrites previous plots there. Assertions check means, medians, 561 gene-pair omissions, trimmed means and pooled RNA–ATAC agreement. Figure numbers follow the research project.

| Figure | Question | Source tables (.csv) |
|---|---|---|
| 3 | Which gene pairs change the mean after INS exclusion? | Contributions, Omit_2 |
| 4 | How does IAPP affect the day 32 and day 39 comparisons? | Summary, After_INS_one_more, Contributions |
| 5 | How sensitive is the mean to trimming and omission? | Contributions, Means, Trimming |
| 6 | What changes when INS is removed from the normalization total? | Figure_5_source (original source filename) |
| 7 | Which loci show differences in RNA and nearby accessibility? | Matched_35 |
| 8 | How does depth adjustment affect sign agreement? | Contributions, Matched_35 |

S1 and S2 denote islet samples. D32 and D39 are days of one differentiation time course. Positive RNA differences indicate higher mean log-normalized expression in β-like cells. ATAC differences are in percentage points. Agreement refers to the signs of group differences.

## Scope and data attribution

This analysis is descriptive. It cannot establish functional maturation or the effect of a genetic perturbation. The script does not process sequencing reads, repeat clustering or reproduce the full upstream study. The two days are not independent biological replicates. The original investigators generated the sequencing datasets. Please cite them separately.

- Augsornworawat et al. (2023), [GSE199636](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE199636), [original study](https://doi.org/10.1038/s41556-023-01150-8). Paired RNA and ATAC measurements.
- Zhu et al. (2023), [GSE202497](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE202497), [original study](https://doi.org/10.1016/j.devcel.2023.03.011). Whole-cell RNA time course.

ChatGPT and Codex assisted with code, figure preparation, numerical checks and documentation. See [CITATION.cff](CITATION.cff) for software citation information.
