"""Check reported comparisons and the paths used by the scientific documentation."""
import re
import unittest
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


class RepositoryTests(unittest.TestCase):
    def test_local_links(self):
        for doc in [ROOT / "README.md", *ROOT.glob("docs/*.md")]:
            for target in re.findall(r'\]\(([^)]+)\)', doc.read_text(encoding="utf8")):
                if target.startswith(("https://", "http://", "#")):
                    continue
                with self.subTest(page=doc.name, target=target):
                    path = (doc.parent / target.split("#")[0]).resolve()
                    self.assertTrue(path.is_relative_to(ROOT) and path.exists())

    def test_shared_reversals(self):
        pairs = pd.read_csv(ROOT / "data/Omit_2.csv", index_col=0)
        self.assertEqual(set(pairs.index[(pairs.S1 < 0) & (pairs.S2 < 0)]),
                         {"FOXO1+PAX6", "FOXO1+IAPP"})

    def test_time_course_counts(self):
        summary = pd.read_csv(ROOT / "data/Summary.csv")
        selected = summary.query("method == 'adjusted' and reference == 'Pool'").set_index("day")
        self.assertEqual(selected.loc[["D32", "D39"], ["beta_n", "ec_n"]].values.tolist(),
                         [[424, 827], [229, 485]])
        for day in ("D32", "D39"):
            separate = summary.query("method == 'adjusted' and day == @day and reference != 'Pool'")
            self.assertEqual(separate.ec_n.sum(), selected.loc[day, "ec_n"])

    def test_foxo1_adjusted_signs(self):
        loci = pd.read_csv(ROOT / "data/Matched_35.csv")
        fox = loci[loci.gene == "FOXO1"]
        self.assertEqual(len(fox), 6)
        self.assertTrue(((fox.RNA_joint > 0) & (fox.ATAC_joint_pp < 0)).all())
