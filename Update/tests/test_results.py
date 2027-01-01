"""Recalculate the reported effects independently of the plotting code."""
import itertools
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"
COLUMNS = ["S1", "S2", "D32", "D39"]


def table(name):
    return pd.read_csv(DATA / (name + ".csv"), index_col=0)


def equal(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=0, atol=1e-10)


class EvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.genes = table("Contributions")
        cls.means = table("Means")
        cls.loci = pd.read_csv(DATA / "Matched_35.csv")
        cls.norm = pd.read_csv(DATA / "Figure_5_source.csv", header=[0, 1], index_col=0)

    def test_gene_panel(self):
        g = self.genes
        self.assertEqual(list(g.columns), COLUMNS)
        self.assertEqual(list(self.means.index), COLUMNS)
        self.assertEqual(g.shape, (34, 4))
        self.assertTrue(g.index.is_unique and "INS" not in g.index)
        self.assertTrue(np.isfinite(g).all().all())
        self.assertEqual((g > 0).sum().tolist(), [13, 17, 12, 17])

    def test_means_and_medians(self):
        equal(self.genes.mean(), self.means["Without INS"])
        equal(self.genes.median(), self.means["Median"])
        equal(self.norm["none", "baseline"], self.means["All genes"])
        reductions = 100 * (1 - self.genes.mean() / self.means["All genes"])
        equal(reductions.round(1), [63.2, 65.1, 84.9, 68.9])

    def test_pair_omissions(self):
        pairs = table("Omit_2")
        self.assertEqual(list(pairs.columns), COLUMNS)
        self.assertEqual(len(pairs), 561)
        g = self.genes
        expected = {frozenset(pair) for pair in itertools.combinations(g.index, 2)}
        self.assertEqual({frozenset(i.split("+")) for i in pairs.index}, expected)
        for label, row in pairs.iterrows():
            equal(g.drop(label.split("+")).mean(), row)
        self.assertEqual((pairs < 0).sum().tolist(), [4, 3, 62, 33])
        self.assertEqual(pairs.index[(pairs < 0).all(axis=1)].tolist(), ["FOXO1+IAPP"])
        equal(pairs.loc["FOXO1+IAPP"], self.means["Without three"])

    def test_trimming(self):
        trimmed = table("Trimming")
        self.assertEqual(list(trimmed.index), list(range(17)))
        for n, row in trimmed.iterrows():
            equal(np.sort(self.genes, axis=0)[n:34-n].mean(axis=0), row)
        equal(trimmed.loc[3], self.means["Trimmed mean"])

    def test_time_course(self):
        extra = table("After_INS_one_more")
        self.assertEqual(set(extra.index), set(self.genes.index))
        for name, row in extra.iterrows():
            equal(self.genes.drop(name)[["D32", "D39"]].mean(), row)
        summary = pd.read_csv(DATA / "Summary.csv")
        pooled = summary.query("method == 'adjusted' and reference == 'Pool'").set_index("day")
        for day in ("D32", "D39"):
            equal(pooled.loc[day, ["full", "no_INS", "median_no_INS"]].astype(float),
                  self.means.loc[day, ["All genes", "Without INS", "Median"]])
            self.assertAlmostEqual(extra.loc["IAPP", day], pooled.loc[day, "min_after_one_more"])

    def test_normalization(self):
        s = self.norm
        self.assertEqual(list(s.index), ["S1 C0", "S2 Pool", "D32 Pool", "D39 Pool"])
        equal(s["INS", "baseline"], self.genes.mean())
        equal(s["INS+IAPP", "baseline"], self.genes.drop("IAPP").mean())
        equal(s["INS+FOXO1+IAPP", "baseline"], self.means["Without three"])
        for mode in ["baseline", "minus_fixed", "minus_rebin"]:
            equal(np.sign(s["INS+IAPP", mode]), [1, 1, -1, -1])
        for mode in ["minus_fixed", "minus_rebin"]:
            equal(np.sign(s["INS+FOXO1+IAPP", mode]), [1, 1, -1, -1])

    def test_matched_loci(self):
        blocks = self.loci.groupby(["comparator", "window_bp"])
        self.assertEqual(set(blocks.groups), set(itertools.product(["pool", "C0", "C4"], [1000, 2000])))
        for _, block in blocks:
            self.assertEqual(len(block), 35)
            self.assertEqual(set(block.gene), set(self.genes.index) | {"INS"})
            self.assertTrue((block.peak_n > 0).all())

    def test_directional_agreement(self):
        z = self.loci.query("comparator == 'pool' and window_bp == 2000")
        raw = np.sign(z.RNA_raw) == np.sign(z.ATAC_raw_pp)
        adjusted = np.sign(z.RNA_joint) == np.sign(z.ATAC_joint_pp)
        self.assertEqual((raw.sum(), adjusted.sum()), (19, 26))
        self.assertEqual(((~raw & adjusted).sum(), (raw & ~adjusted).sum()), (13, 6))

    def test_reference_effect(self):
        for ref, sign in [("C0", -1), ("C4", 1)]:
            z = self.loci.query("gene == 'NKX6-1' and comparator == @ref")
            equal(np.sign(z[["RNA_joint", "ATAC_joint_pp"]]), np.full((2, 2), sign))


if __name__ == "__main__":
    unittest.main()
