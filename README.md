# Beta-RegAtlas

**How much does a single transcript influence a β-cell development score?** This Python analysis examines the contribution of individual genes, normalization choices and reference cell populations to differences between β-like and enterochromaffin-like cells in human stem cell-derived islets.

In two islet samples, omitting *INS* reduced the mean difference across the developmental panel by 63.2% and 65.1%. Among the remaining 34 genes, the mean difference was positive and the median negative in both samples. These descriptive comparisons do not establish functional maturation or the effect of a genetic perturbation.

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

This release starts from derived summary tables. It does not process sequencing reads, repeat clustering or reproduce the full upstream study. The two days are not independent biological replicates. The original investigators generated the sequencing datasets. Please cite them separately.

- Augsornworawat et al. (2023), [GSE199636](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE199636), [original study](https://doi.org/10.1038/s41556-023-01150-8). Paired RNA and ATAC measurements.
- Zhu et al. (2023), [GSE202497](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE202497), [original study](https://doi.org/10.1016/j.devcel.2023.03.011). Whole-cell RNA time course.

ChatGPT and Codex assisted with code, figure preparation, numerical checks and documentation. See CITATION.cff for software citation information.
