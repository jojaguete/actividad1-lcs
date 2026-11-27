# Actividad 1: Diseño, análisis y comparación de algoritmos (LCS)

Este repositorio contiene la implementación y el estudio empírico de tres enfoques algorítmicos para resolver el problema de la **Subsecuencia Común Más Larga (LCS)** entre dos cadenas:

* **Versión A (`lcs_recursive`):** Recursiva directa sin memorización, con complejidad temporal $O(2^{m+n})$ y espacial $O(m+n)$.
* **Versión B (`lcs_hirschberg`):** Estrategia divide y conquista de Hirschberg, con complejidad temporal $O(m \cdot n)$ y espacial lineal $O(\min(m, n))$.
* **Versión C (`lcs_dp_tabular`):** Programación dinámica tabular con reconstrucción hacia atrás (*backtracking*), con complejidad temporal $O(m \cdot n)$ y espacial $O(m \cdot n)$.

## Estructura del proyecto

El código fuente está desarrollado íntegramente en Python 3 empleando únicamente su biblioteca estándar, sin dependencias externas. El módulo `lcs_algorithms.py` implementa las tres variantes del algoritmo, mientras que `test_lcs.py` reúne las pruebas unitarias (`unittest`) que verifican la validez y longitud óptima de las subsecuencias obtenidas sobre cadenas vacías, idénticas, disjuntas y casos clásicos.

Por su parte, `benchmark.py` ejecuta la comparativa empírica generando siete parejas de secuencias genómicas (`A, C, G, T`) de longitud creciente desde $n = 10$ hasta $n = 2\,000$. Para garantizar mediciones aisladas, cada ejecución corre en un subproceso independiente registrando el tiempo efectivo de CPU (`time.process_time()`) y el pico máximo de memoria (`tracemalloc`), aplicando un límite de tiempo (*timeout*) de 3 segundos a la versión recursiva directa. Finalmente, `main.py` actúa como punto de entrada único lanzando primero la batería de validación y después los experimentos, y el archivo `Makefile` automatiza su ejecución mediante `make run`.

## Requisitos e instrucciones de ejecución

El proyecto requiere **Python 3.9 o superior** y no necesita instalar paquetes adicionales. Para reproducir las pruebas y los experimentos con un único comando desde la raíz del repositorio, ejecuta `make run` en entornos con `make` (Linux o macOS) o directamente `python main.py` en cualquier sistema operativo (Windows, Linux o macOS).

## Resultados generados

Al finalizar la ejecución, el programa imprime la tabla comparativa en consola y genera la carpeta `results/` con la tabla numérica en formato CSV (`resultados_lcs.csv`) y las gráficas vectoriales de tiempo de CPU (`tiempo_cpu.svg`) y consumo máximo de memoria (`memoria_max.svg`).
