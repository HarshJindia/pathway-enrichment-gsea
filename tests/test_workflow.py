import unittest
import numpy as np
import pandas as pd
from ranking import rank_genes


class WorkflowTests(unittest.TestCase):
    def test_ranking_keeps_nonsignificant_genes_and_ties(self):
        t = pd.DataFrame({"gene": ["B", "A", "C"], "log2fc": [1, 1, -2], "p_value": [.9, .9, .01]})
        self.assertEqual(rank_genes(t).gene.tolist(), ["A", "B", "C"])
        self.assertEqual(len(rank_genes(t)), 3)


if __name__ == "__main__":
    unittest.main()
