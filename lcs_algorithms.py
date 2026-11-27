"""
Implementación de tres enfoques algorítmicos para calcular la
Subsecuencia Común Más Larga (LCS) de dos cadenas X e Y:
  - Versión A: Recursiva directa sin memorización.
  - Versión B: Divide y conquista de Hirschberg (espacio lineal).
  - Versión C: Programación dinámica tabular con reconstrucción hacia atrás.
"""

from typing import List, Tuple


# ==============================================================================
# VERSIÓN A: Recursiva directa (sin memorización)
# ==============================================================================
def lcs_recursive(X: str, Y: str) -> str:
    """
    Calcula la LCS mediante recursión pura desde el final de ambas cadenas.
    Complejidad temporal: O(2^(m+n))
    Complejidad espacial: O(m+n) por la profundidad de la pila de llamadas.
    """
    def _rec(i: int, j: int) -> str:
        # Caso base: alguna de las cadenas está vacía
        if i == 0 or j == 0:
            return ""
        # Si los últimos caracteres coinciden, forman parte de la LCS
        if X[i - 1] == Y[j - 1]:
            return _rec(i - 1, j - 1) + X[i - 1]
        # Si no coinciden, exploramos ambas ramas y nos quedamos con la más larga
        sub1 = _rec(i - 1, j)
        sub2 = _rec(i, j - 1)
        return sub1 if len(sub1) >= len(sub2) else sub2

    return _rec(len(X), len(Y))


# ==============================================================================
# VERSIÓN B: Estrategia Divide y Conquista de Hirschberg
# ==============================================================================
def _lcs_lengths_row(X: str, Y: str) -> List[int]:
    """
    Calcula únicamente la última fila de la tabla de longitudes de LCS
    usando solo dos vectores unidimensionales de tamaño len(Y) + 1.
    Espacio utilizado: O(n).
    """
    n = len(Y)
    prev = [0] * (n + 1)
    curr = [0] * (n + 1)

    for ch_x in X:
        for j in range(1, n + 1):
            if ch_x == Y[j - 1]:
                curr[j] = prev[j - 1] + 1
            else:
                curr[j] = prev[j] if prev[j] >= curr[j - 1] else curr[j - 1]
        prev, curr = curr, [0] * (n + 1)

    return prev


def lcs_hirschberg(X: str, Y: str) -> str:
    """
    Algoritmo de Hirschberg (1975): combina programación dinámica en espacio
    lineal con divide y vencerás para reconstruir la LCS.
    Complejidad temporal: O(m * n)
    Complejidad espacial: O(min(m, n))
    """
    # Garantizamos que Y sea la cadena más corta para acotar la memoria a O(min(m, n))
    if len(X) < len(Y):
        return lcs_hirschberg(Y, X)

    m, n = len(X), len(Y)

    # Casos base
    if m == 0 or n == 0:
        return ""
    if m == 1:
        return X if X in Y else ""
    if n == 1:
        return Y if Y in X else ""

    # Fase 1: Dividir X por la mitad
    mid = m // 2
    X_left = X[:mid]
    X_right = X[mid:]

    # Calculamos las longitudes de LCS para la mitad izquierda hacia adelante
    # y para la mitad derecha hacia atrás (cadenas invertidas)
    L_left = _lcs_lengths_row(X_left, Y)
    L_right = _lcs_lengths_row(X_right[::-1], Y[::-1])

    # Fase 2: Encontrar el punto óptimo de corte k en Y que maximiza L_left[k] + L_right[n - k]
    best_k = 0
    max_score = -1
    for k in range(n + 1):
        score = L_left[k] + L_right[n - k]
        if score > max_score:
            max_score = score
            best_k = k

    # Fase 3: Conquistar recursivamente ambas mitades y concatenar
    return (
        lcs_hirschberg(X_left, Y[:best_k])
        + lcs_hirschberg(X_right, Y[best_k:])
    )


# ==============================================================================
# VERSIÓN C: Programación Dinámica Tabular
# ==============================================================================
def lcs_dp_tabular(X: str, Y: str) -> str:
    """
    Calcula la LCS construyendo la tabla completa dp de dimensiones (m+1) x (n+1)
    y reconstruyendo la subsecuencia mediante backtracking desde dp[m][n].
    Complejidad temporal: O(m * n)
    Complejidad espacial: O(m * n)
    """
    m, n = len(X), len(Y)
    # Inicialización de la tabla (m+1) x (n+1) con ceros
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Rellenado de la tabla de arriba a abajo y de izquierda a derecha
    for i in range(1, m + 1):
        ch_x = X[i - 1]
        row_prev = dp[i - 1]
        row_curr = dp[i]
        for j in range(1, n + 1):
            if ch_x == Y[j - 1]:
                row_curr[j] = row_prev[j - 1] + 1
            else:
                row_curr[j] = row_prev[j] if row_prev[j] >= row_curr[j - 1] else row_curr[j - 1]

    # Reconstrucción de la solución óptima hacia atrás (backtracking)
    lcs_chars: List[str] = []
    i, j = m, n
    while i > 0 and j > 0:
        if X[i - 1] == Y[j - 1]:
            lcs_chars.append(X[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    lcs_chars.reverse()
    return "".join(lcs_chars)