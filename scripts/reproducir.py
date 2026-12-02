"""Reproduce TODOS los resultados del proyecto (figuras, pesos, métricas).

    uv run python scripts/reproducir.py            # todo (≈ 2 min), sin cuenta IBM
    uv run python scripts/reproducir.py --rapido   # barren plateau con menos muestras
    uv run python scripts/reproducir.py --qpu      # + Acto 4 en una QPU REAL (consume ~1-2 min de QPU)

Salidas: results/figures/*.png, results/weights/*.npz, results/qpu_jobs/*.json, results/metrics.json
"""

import argparse
import json
import os
import time

os.environ.setdefault("MPLBACKEND", "Agg")

from qml_demo import experiments as ex  # noqa: E402


def step(title, fn, *args, **kwargs):
    t = time.time()
    print(f"▶ {title} ...", flush=True)
    out = fn(*args, **kwargs)
    print(f"  ✓ {time.time() - t:.1f} s", flush=True)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rapido", action="store_true", help="menos muestras en barren plateau")
    ap.add_argument("--qpu", action="store_true", help="ejecutar el Acto 4 en una QPU real de IBM")
    args = ap.parse_args()

    m = {}
    step("Figura del circuito", ex.circuit_figure)
    m["acto1_fourier"] = step("Acto 1: serie de Fourier", ex.fourier_intuition)
    m["acto2_moons"] = step("Acto 2: clásico vs cuántico (moons)", ex.classical_vs_quantum, "moons")
    m["acto2_circles"] = step("Acto 2: clásico vs cuántico (circles)", ex.classical_vs_quantum, "circles")
    m["kernel"] = step("Kernel cuántico: reps y escala", ex.kernel_study)
    m["shots"] = step("Ruido de muestreo (shots)", ex.shots_study)
    m["acto3_ruido"] = step("Acto 3: fake backend con ruido", ex.noise_study)

    from qml_demo.ibm import fake_backend
    m["acto4_fake"] = step("Acto 4 (respaldo): grilla en fake backend", ex.decision_map_on_backend, fake_backend(), tag="fake")
    if args.qpu:
        from qml_demo.ibm import get_service
        backend = get_service().least_busy(simulator=False, operational=True)
        print(f"  QPU elegida: {backend.name}")
        m["acto4_qpu"] = step("Acto 4: grilla en QPU REAL", ex.decision_map_on_backend, backend, tag="qpu")

    m["barren_plateau"] = step("Extra: barren plateau", ex.barren_plateau, n_samples=60 if args.rapido else 200)

    path = ex.ROOT / "results" / "metrics.json"
    path.write_text(json.dumps(m, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nMétricas en {path}")
    for d in ("moons", "circles"):
        print(f"\n{d}:")
        for k, v in m[f"acto2_{d}"]["accuracy_test"].items():
            print(f"  {k:28s} {v:.3f}")


if __name__ == "__main__":
    main()
