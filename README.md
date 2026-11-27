# \# Actividad 1: Diseño, análisis y comparación de algoritmos (LCS)

# 

# Implementación y estudio empírico de tres algoritmos para calcular la \*\*Subsecuencia Común Más Larga (LCS)\*\* de dos cadenas:

# \- \*\*Versión A (`lcs\_recursive`):\*\* Recursiva directa sin memorización — Tiempo $O(2^{m+n})$, Espacio $O(m+n)$.

# \- \*\*Versión B (`lcs\_hirschberg`):\*\* Estrategia Divide y Conquista de Hirschberg — Tiempo $O(m \\cdot n)$, Espacio $O(\\min(m, n))$.

# \- \*\*Versión C (`lcs\_dp\_tabular`):\*\* Programación Dinámica Tabular con reconstrucción hacia atrás — Tiempo $O(m \\cdot n)$, Espacio $O(m \\cdot n)$.

# 

# \---

# 

# \## Estructura del repositorio

# 

# Todos los archivos de código fuente están escritos en Python 3 (`.py`) utilizando únicamente su biblioteca estándar:

# 

# \- \*\*`lcs\_algorithms.py`\*\*: Módulo principal con la implementación de las tres versiones del algoritmo LCS (A, B y C).

# \- \*\*`test\_lcs.py`\*\*: Batería de pruebas unitarias (`unittest`) que valida que las tres versiones devuelven subsecuencias válidas y de longitud óptima idéntica en cadenas vacías, idénticas, disjuntas y ejemplos clásicos.

# \- \*\*`benchmark.py`\*\*: Script de experimentación empírica. Genera 7 parejas de secuencias de ADN (`A, C, G, T`) de longitud creciente ($n \\in \\{10, 14, 18, 100, 500, 1000, 2000\\}$), mide el tiempo de CPU (`time.process\_time()`) y el pico máximo de memoria (`tracemalloc`) en procesos aislados, aplica un \*timeout\* controlado de 3 s a la Versión A, y exporta los resultados.

# \- \*\*`main.py`\*\*: Punto de entrada único que automatiza todo el flujo de trabajo en dos fases secuenciales:

# &#x20; 1. Ejecuta las pruebas unitarias de `test\_lcs.py`.

# &#x20; 2. Si las pruebas son exitosas, lanza el banco de experimentos de `benchmark.py`.

# \- \*\*`Makefile`\*\*: Archivo de automatización que permite lanzar `main.py` mediante el comando `make run` (o limpiar resultados previos con `make clean`).

# 

# \---

# 

# \## Requisitos del sistema

# 

# \- \*\*Python 3.9 o superior\*\* (no requiere instalar paquetes externos; emplea únicamente librerías nativas de Python).

# \- \*(Opcional)\* Utilidad `make` si se desea ejecutar mediante `Makefile`.

# 

# \---

# 

# \## Instrucciones de ejecución (comando único)

# 

# Clona el repositorio, accede al directorio del proyecto y ejecuta \*\*uno\*\* de los siguientes comandos según tu sistema operativo:

# 

# \- \*\*Opción 1 (Linux / macOS / entornos con `make`):\*\* ejecuta `make run` (internamente invoca `python3 main.py`).

# \- \*\*Opción 2 (Directo con Python en Windows / Linux / macOS):\*\* ejecuta `python main.py` (en algunos sistemas Linux/macOS puede requerir `python3 main.py`).

# 

# \---

# 

# \## Salidas generadas automáticamente

# 

# Al finalizar la ejecución del comando único, el programa muestra la tabla comparativa por consola y crea el directorio `results/` con los siguientes artefactos:

# \- `results/resultados\_lcs.csv`: Tabla numérica con longitudes, tiempos de CPU (s) y picos máximos de memoria (KB).

# \- `results/tiempo\_cpu.svg`: Gráfica comparativa del tiempo de CPU frente al tamaño de entrada.

# \- `results/memoria\_max.svg`: Gráfica comparativa del pico máximo de memoria frente al tamaño de entrada.

