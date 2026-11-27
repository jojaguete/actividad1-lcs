"""
Pruebas unitarias para verificar que las versiones A, B y C devuelven
subsecuencias válidas y de longitud óptima idéntica.
"""

import unittest
from lcs_algorithms import lcs_recursive, lcs_hirschberg, lcs_dp_tabular


def is_subsequence(sub: str, full: str) -> bool:
    """Comprueba si 'sub' es una subsecuencia válida de 'full'."""
    it = iter(full)
    return all(ch in it for ch in sub)


class TestLCSAlgorithms(unittest.TestCase):
    def verify_all(self, X: str, Y: str, expected_len: int):
        res_a = lcs_recursive(X, Y)
        res_b = lcs_hirschberg(X, Y)
        res_c = lcs_dp_tabular(X, Y)

        for name, res in [("Versión A", res_a), ("Versión B", res_b), ("Versión C", res_c)]:
            self.assertEqual(len(res), expected_len, f"{name} falló en longitud para ({X}, {Y})")
            self.assertTrue(is_subsequence(res, X), f"{name} no es subsecuencia de X")
            self.assertTrue(is_subsequence(res, Y), f"{name} no es subsecuencia de Y")

    def test_empty_strings(self):
        self.verify_all("", "", 0)
        self.verify_all("ABCDE", "", 0)
        self.verify_all("", "XYZ", 0)

    def test_identical_strings(self):
        self.verify_all("ACGTACGT", "ACGTACGT", 8)

    def test_disjoint_strings(self):
        self.verify_all("AAAA", "TTTT", 0)

    def test_classic_examples(self):
        self.verify_all("ABCBDAB", "BDCABA", 4)
        self.verify_all("AGGTAB", "GXTXAYB", 4)
        self.verify_all("XMJYAUZ", "MZJAWXU", 4)


if __name__ == "__main__":
    unittest.main()