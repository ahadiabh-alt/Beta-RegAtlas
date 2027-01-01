# Beta-RegAtlas

**How individual genes shape β-cell developmental scores in human stem cell-derived islets**

[Study design](docs/methods.md) · [Figure gallery](docs/figures.md) · [Data dictionary](docs/data.md) · [Reproduce the results](#reproduce-the-results) · [Cite the project](CITATION.cff)

A higher average expression score can hide lower expression of most genes in a panel. In the first islet sample, just **13 of 34 genes** had higher expression in β-like nuclei than in enterochromaffin-like (EC-like) nuclei after *INS* exclusion. Their combined differences outweighed those of the other 21 genes.

[![Across two islet samples and two time points, removing INS reduces the mean RNA difference. Every remaining mean is positive and every median is negative.](docs/overview.png)](docs/overview.png)

**Reading the chart.** Each line joins the 35-gene mean to the mean after removing *INS* from the score. Diamonds show the median of the remaining 34 gene differences. The top rows represent two single-nucleus samples. The lower rows represent two observations from one whole-cell differentiation time course. [Source values](data/Means.csv) · [Chart code](docs/overview.py)

## Three findings

| Question | Result | Evidence |
|---|---|---|
| How much does *INS* influence the score? | Excluding *INS* reduced the mean difference by **63.2% in S1** and **65.1% in S2**. The median across the remaining genes was negative in both samples. | [Panel means](data/Means.csv) · [Gene differences](data/Contributions.csv) |
| Does the same gene sustain the difference across studies? | Removing *IAPP* after *INS* reversed the mean on days 32 and 39. Both islet sample means remained positive. | [Time course](gallery/Figure_4.png) · [Normalization](gallery/Figure_6.png) |
| Do expression and local accessibility agree? | In S2, RNA and ATAC differences had matching signs at **19 of 35 loci** before depth adjustment and **26 of 35** afterwards. Thirteen gained agreement and six lost it. | [Matched loci](data/Matched_35.csv) · [Agreement](gallery/Figure_8.png) |

## A closer look at individual genes

[![Gene differences in S1 and S2 and the means after each of 561 possible two-gene omissions. Two highlighted pairs reverse both sample means.](gallery/Figure_3.png)](gallery/Figure_3.png)

After excluding *INS*, two of the 561 possible additional gene pairs reversed the sign of the mean in both nuclear samples. Only the *FOXO1* and *IAPP* pair did so in all four comparisons under baseline normalization. **That result depends on the denominator.** Removing *INS* counts from the normalization total restored positive means in S1 and S2.

[Explore all six figures and their input tables →](docs/figures.md)

## Reproduce the results

Start in the repository root with Python 3.12 on macOS or Linux.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python plots.py
python docs/overview.py
```

The [nine tests](tests/test_results.py) check the reported values against the eight [summary tables](data/), including every gene-pair omission. The [plotting script](plots.py) writes PNG, PDF, SVG and preview files to `Figures/`. The overview command regenerates `docs/overview.png`. Rerunning the scripts replaces those outputs. The archived gallery stays unchanged.

## Scope and attribution

This repository reproduces figures and numerical checks from **derived tables**. Read alignment, cell calling, clustering and depth adjustment took place upstream. The comparisons describe the sampled populations. They cannot establish β-cell function, lineage history or the causal effect of changing a gene.

**Project contact** · [Alireza Ahadiabhari](https://github.com/ahadiabh-alt)  
**Software citation** · [CITATION.cff](CITATION.cff)

Please credit the investigators who generated the measurements separately from this analysis.

- Augsornworawat et al. (2023). Paired nuclear RNA and chromatin accessibility. [Nature Cell Biology](https://doi.org/10.1038/s41556-023-01150-8) · [GSE199636](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE199636)
- Zhu et al. (2023). Whole-cell RNA time course. [Developmental Cell](https://doi.org/10.1016/j.devcel.2023.03.011) · [GSE202497](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE202497)

ChatGPT and Codex assisted with programming, numerical checks, figure preparation and documentation.
