"""
Punto de entrada único del proyecto:
1. Ejecuta las pruebas unitarias de validación.
2. Ejecuta los experimentos de rendimiento y genera tablas y gráficas.
"""

import sys
import unittest
from test_lcs import TestLCSAlgorithms
from benchmark import run_benchmarks


def main():
    print(">>> FASE 1: Ejecutando pruebas unitarias de validación...")
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestLCSAlgorithms)
    runner = unittest.TextTestRunner(verbosity=2)
    test_result = runner.run(suite)

    if not test_result.wasSuccessful():
        print("Error: Las pruebas unitarias fallaron.")
        sys.exit(1)

    print("\n>>> FASE 2: Ejecutando banco de experimentos (CPU y Memoria)...")
    run_benchmarks()


if __name__ == "__main__":
    main()