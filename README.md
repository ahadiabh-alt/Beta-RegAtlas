# Beta-RegAtlas
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25857172.svg)](https://doi.org/10.5281/zenodo.25857172)
[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Reproducibility](https://github.com/ahadiabh-alt/Beta-RegAtlas/actions/workflows/reproduce.yml/badge.svg)](https://github.com/ahadiabh-alt/Beta-RegAtlas/actions)

**Sensitivity of a 35-gene β-cell development score in human stem cell-derived islets**

[Study design](docs/methods.md) · [Figure gallery](docs/figures.md) · [Data dictionary](docs/data.md) · [Reproduce the results](#reproduce-the-results) · [Cite the project](CITATION.cff)

How much does the insulin gene (*INS*) influence the difference between β-like and enterochromaffin-like (EC-like) cells? In two islet samples, excluding *INS* reduced the mean expression difference by **63.2% and 65.1%**. In the first sample, only 13 of the remaining 34 genes had higher expression in β-like nuclei, yet the mean difference stayed positive.

This Python analysis uses eight derived tables from two studies. It compares two nuclear samples (S1 and S2) with two time points from one whole-cell differentiation series (days 32 and 39). The score summarizes expression differences across genes. It does not measure insulin secretion or functional maturity.

[![Across two islet samples and two time points, removing INS reduces the mean RNA difference. Every remaining mean is positive and every median is negative.](docs/overview.png)](docs/overview.png)

**Reading the chart.** Each line joins the 35-gene mean to the mean after removing *INS* from the score. Diamonds show the median of the remaining 34 gene differences. The top rows represent two single-nucleus samples. The lower rows represent two observations from one whole-cell differentiation time course. [Source values](data/Means.csv) · [Chart code](docs/overview.py)

## Three findings

| Question | Result | Evidence |
|---|---|---|
| How much does *INS* influence the score? | Excluding *INS* reduced the mean difference by **63.2% in S1** and **65.1% in S2**. The median across the remaining genes was negative in both samples. | [Panel means](data/Means.csv) · [Gene differences](data/Contributions.csv) |
| Does the same gene sustain the difference across studies? | Removing *IAPP* after *INS* changed the mean difference from positive to negative on days 32 and 39. The mean difference remained positive in both nuclear samples. | [Time course](gallery/Figure_4.png) · [Normalization](gallery/Figure_6.png) |
| Do expression and local accessibility agree? | In S2, using the pooled EC-like reference and ±2 kb windows, RNA and ATAC differences had matching signs at **19 of 35 loci** before depth adjustment and **26 of 35** afterwards. Thirteen gained agreement and six lost it. | [Matched loci](data/Matched_35.csv) · [Agreement](gallery/Figure_8.png) |

## A closer look at individual genes

[![Gene differences in S1 and S2 and the means after each of 561 possible two-gene omissions. Two highlighted pairs reverse both sample means.](gallery/Figure_3.png)](gallery/Figure_3.png)

After excluding *INS*, two of the 561 possible additional gene pairs reversed the sign of the mean in both nuclear samples. Only the *FOXO1* and *IAPP* pair did so in all four comparisons under baseline normalization. **That result depends on the denominator.** For the *FOXO1* and *IAPP* omission, removing *INS* counts from the normalization total restored positive means in S1 and S2.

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
python scripts/check_exports.py
```

The [13 tests](tests/) check the [summary tables](data/), all 561 gene-pair omissions and local documentation paths. The [export check](scripts/check_exports.py) checks image dimensions, PDF boundaries and SVG structure. See the [reproduction report](docs/reproduction.md) for results and limits. The [plotting script](plots.py) writes PNG, PDF, SVG and preview files to `Figures/`. The overview command regenerates `docs/overview.png`. Rerunning the scripts replaces those outputs. The archived gallery stays unchanged.

## Scope and attribution

This repository reproduces figures and numerical checks from **derived tables**. Read alignment, cell calling, clustering and depth adjustment took place upstream. The comparisons describe the sampled populations. They cannot establish β-cell function, lineage history or the causal effect of changing a gene.

**Project contact** · [Alireza Ahadiabhari](https://github.com/ahadiabh-alt)  
**Software citation** · [CITATION.cff](CITATION.cff)
### How to cite Beta-RegAtlas

Ahadiabhari, A. (2027). *Beta-RegAtlas: Single-cell multi-omics reveals gene-set and normalization-dependent variation in β-cell developmental signatures and RNA–chromatin accessibility concordance in human stem cell-derived islets* (Version 1.0.0) [Computer software]. Zenodo.

**Version-specific DOI:** [10.5281/zenodo.25857172](https://doi.org/10.5281/zenodo.25857172)

**All-versions DOI:** [10.5281/zenodo.25857171](https://doi.org/10.5281/zenodo.25857171)

**Software release:** [Beta-RegAtlas v1.0.0](https://github.com/ahadiabh-alt/Beta-RegAtlas/releases/tag/v1.0.0)

### Original data sources
Please credit the investigators who generated the measurements separately from this analysis.

- Augsornworawat et al. (2023). Paired nuclear RNA and chromatin accessibility. [Nature Cell Biology](https://doi.org/10.1038/s41556-023-01150-8) · [GSE199636](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE199636)
- Zhu et al. (2023). Whole-cell RNA time course. [Developmental Cell](https://doi.org/10.1016/j.devcel.2023.03.011) · [GSE202497](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE202497)

## Research independence

Beta-RegAtlas is an independent computational research
project developed by Alireza Ahadiabhari using publicly
available datasets. No institutional funding, proprietary
datasets or unpublished laboratory data were used.

The analyses and interpretations are those of the author
and do not represent the views of any affiliated institution.
