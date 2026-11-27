"""
Banco de pruebas empíricas para comparar:
  - Versión A (Recursiva directa)
  - Versión B (Hirschberg)
  - Versión C (Programación dinámica tabular)

Mide tiempo de CPU (time.process_time) y pico de memoria (tracemalloc),
exporta los datos a CSV y genera gráficas comparativas en formato SVG.
"""

import csv
import multiprocessing
import os
import random
import time
import tracemalloc
from typing import Dict, List, Optional, Tuple

from lcs_algorithms import lcs_recursive, lcs_hirschberg, lcs_dp_tabular


def generate_datasets(seed: int = 42) -> List[Tuple[str, str]]:
    """
    Genera 7 parejas de secuencias de ADN ({A, C, G, T}) de longitud creciente,
    desde n=10 hasta n=2000 (>= 1000 símbolos exigidos en el enunciado).
    """
    rng = random.Random(seed)
    alphabet = "ACGT"
    lengths = [10, 14, 18, 100, 500, 1000, 2000]
    datasets = []
    for length in lengths:
        s1 = "".join(rng.choice(alphabet) for _ in range(length))
        s2 = "".join(rng.choice(alphabet) for _ in range(length))
        datasets.append((s1, s2))
    return datasets


def _worker_measure(func_name: str, X: str, Y: str, queue: multiprocessing.Queue):
    """Ejecuta el algoritmo en un proceso aislado para medir CPU y RAM limpiamente."""
    funcs = {
        "A": lcs_recursive,
        "B": lcs_hirschberg,
        "C": lcs_dp_tabular,
    }
    func = funcs[func_name]

    tracemalloc.start()
    t0 = time.process_time()
    result = func(X, Y)
    cpu_time = time.process_time() - t0
    _, peak_mem = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    queue.put((len(result), cpu_time, peak_mem))


def measure_with_timeout(
    func_name: str, X: str, Y: str, timeout_sec: float = 5.0
) -> Tuple[Optional[int], Optional[float], Optional[int]]:
    """Ejecuta la medición con límite de tiempo para controlar la explosión exponencial de A."""
    q = multiprocessing.Queue()
    p = multiprocessing.Process(target=_worker_measure, args=(func_name, X, Y, q))
    p.start()
    p.join(timeout=timeout_sec)

    if p.is_alive():
        p.terminate()
        p.join()
        return None, None, None

    if not q.empty():
        return q.get()
    return None, None, None


def save_svg_chart(results: List[Dict], metric: str, filename: str, title: str, y_label: str):
    """Genera una gráfica lineal limpia en formato SVG sin dependencias externas."""
    width, height = 760, 420
    pad_l, pad_r, pad_t, pad_b = 85, 160, 50, 60
    plot_w = width - pad_l - pad_r
    plot_h = height - pad_t - pad_b

    lengths = [r["length"] for r in results]
    x_positions = [pad_l + (i / (len(lengths) - 1)) * plot_w for i in range(len(lengths))]

    series_keys = [
        ("A", f"A_{metric}", "#d9534f", "Versión A (Recursiva)"),
        ("B", f"B_{metric}", "#0275d8", "Versión B (Hirschberg)"),
        ("C", f"C_{metric}", "#5cb85c", "Versión C (PD Tabular)"),
    ]

    all_vals = []
    for _, key, _, _ in series_keys:
        for r in results:
            if r[key] is not None:
                all_vals.append(r[key])

    max_val = max(all_vals) if all_vals else 1.0
    if max_val == 0:
        max_val = 1.0

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'style="font-family: Arial, sans-serif; background: #ffffff;">',
        f'<text x="{width/2}" y="28" text-anchor="middle" font-size="15" font-weight="bold">{title}</text>',
        f'<line x1="{pad_l}" y1="{pad_t}" x2="{pad_l}" y2="{pad_t + plot_h}" stroke="#333" stroke-width="1.5"/>',
        f'<line x1="{pad_l}" y1="{pad_t + plot_h}" x2="{pad_l + plot_w}" y2="{pad_t + plot_h}" stroke="#333" stroke-width="1.5"/>',
        f'<text x="20" y="{pad_t + plot_h/2}" text-anchor="middle" font-size="12" transform="rotate(-90, 20, {pad_t + plot_h/2})">{y_label}</text>',
        f'<text x="{pad_l + plot_w/2}" y="{height - 15}" text-anchor="middle" font-size="12">Longitud de cadenas (m = n)</text>',
    ]

    # Líneas horizontales y etiquetas del eje Y
    for step in range(6):
        val = (step / 5) * max_val
        y = pad_t + plot_h - (step / 5) * plot_h
        lines.append(f'<line x1="{pad_l}" y1="{y:.1f}" x2="{pad_l + plot_w}" y2="{y:.1f}" stroke="#e0e0e0" stroke-dasharray="4"/>')
        lines.append(f'<text x="{pad_l - 8}" y="{y + 4:.1f}" text-anchor="end" font-size="10">{val:.2f}</text>')

    # Etiquetas del eje X
    for x, n_len in zip(x_positions, lengths):
        lines.append(f'<text x="{x:.1f}" y="{pad_t + plot_h + 18}" text-anchor="middle" font-size="10">{n_len}</text>')

    # Dibujo de series
    for idx, (_, key, color, label) in enumerate(series_keys):
        pts = []
        for x, r in zip(x_positions, results):
            val = r[key]
            if val is not None:
                y = pad_t + plot_h - (val / max_val) * plot_h
                pts.append((x, y))
        if pts:
            poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
            lines.append(f'<polyline fill="none" stroke="{color}" stroke-width="2.5" points="{poly}"/>')
            for x, y in pts:
                lines.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{color}"/>')

        # Leyenda
        ly = pad_t + 20 + idx * 24
        lx = pad_l + plot_w + 15
        lines.append(f'<rect x="{lx}" y="{ly - 9}" width="14" height="14" fill="{color}"/>')
        lines.append(f'<text x="{lx + 20}" y="{ly + 2}" font-size="11">{label}</text>')

    lines.append("</svg>")
    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def run_benchmarks():
    os.makedirs("results", exist_ok=True)
    datasets = generate_datasets()
    results = []

    print("\n" + "=" * 92)
    print(f"{'N':>6} | {'LCS':>4} | {'CPU A (s)':>11} | {'MEM A (KB)':>11} | {'CPU B (s)':>11} | {'MEM B (KB)':>11} | {'CPU C (s)':>11} | {'MEM C (KB)':>11}")
    print("=" * 92)

    for s1, s2 in datasets:
        n = len(s1)
        # Para n > 20 la versión A tarda minutos/horas; aplicamos timeout de 3 segundos
        len_a, cpu_a, mem_a = measure_with_timeout("A", s1, s2, timeout_sec=3.0)
        len_b, cpu_b, mem_b = measure_with_timeout("B", s1, s2, timeout_sec=30.0)
        len_c, cpu_c, mem_c = measure_with_timeout("C", s1, s2, timeout_sec=30.0)

        assert len_b == len_c, f"Discrepancia entre Hirschberg y DP en n={n}"
        if len_a is not None:
            assert len_a == len_b, f"Discrepancia con Recursiva en n={n}"

        row = {
            "length": n,
            "lcs_len": len_b,
            "A_cpu_s": round(cpu_a, 6) if cpu_a is not None else None,
            "A_mem_kb": round(mem_a / 1024, 2) if mem_a is not None else None,
            "B_cpu_s": round(cpu_b, 6),
            "B_mem_kb": round(mem_b / 1024, 2),
            "C_cpu_s": round(cpu_c, 6),
            "C_mem_kb": round(mem_c / 1024, 2),
        }
        results.append(row)

        a_cpu_str = f"{row['A_cpu_s']:.5f}" if row["A_cpu_s"] is not None else "Timeout (>3s)"
        a_mem_str = f"{row['A_mem_kb']:.2f}" if row["A_mem_kb"] is not None else "-"
        print(
            f"{n:>6} | {len_b:>4} | {a_cpu_str:>13} | {a_mem_str:>11} | "
            f"{row['B_cpu_s']:>11.5f} | {row['B_mem_kb']:>11.2f} | "
            f"{row['C_cpu_s']:>11.5f} | {row['C_mem_kb']:>11.2f}"
        )

    # Exportar CSV
    csv_path = os.path.join("results", "resultados_lcs.csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(results[0].keys()))
        writer.writeheader()
        writer.writerows(results)

    # Exportar gráficas SVG
    save_svg_chart(results, "cpu_s", os.path.join("results", "tiempo_cpu.svg"), "Comparativa de Tiempo de CPU (LCS)", "Tiempo CPU (segundos)")
    save_svg_chart(results, "mem_kb", os.path.join("results", "memoria_max.svg"), "Comparativa de Pico Máximo de Memoria (LCS)", "Memoria máxima (KB)")
    print("=" * 92)
    print(f"Resultados exportados en '{csv_path}' y gráficas en 'results/'.\n")


if __name__ == "__main__":
    run_benchmarks()