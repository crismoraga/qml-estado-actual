"""Ejecución en backends de IBM: fake backend con ruido (Acto 3) y QPU real (Acto 4).

Flujo: circuito parametrizado → medir → transpilar UNA vez al ISA del backend →
un solo PUB de ``SamplerV2`` con todas las combinaciones (x, θ*) → ⟨Z⟩ por punto.

Uso por línea de comandos:
    uv run python -m qml_demo.ibm --check        # prueba credenciales y lista backends
"""

from __future__ import annotations

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from dotenv import load_dotenv
from qiskit import QuantumCircuit
from qiskit.transpiler import generate_preset_pass_manager
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
from qiskit_ibm_runtime.fake_provider import FakeFez

from .circuits import reuploading_circuit

RESULTS_DIR = Path(__file__).resolve().parents[2] / "results" / "qpu_jobs"


def get_service() -> QiskitRuntimeService:
    """Cuenta guardada con ``save_account`` o, si no existe, token de ``.env``."""
    load_dotenv()
    try:
        return QiskitRuntimeService()
    except Exception:
        token = os.getenv("IBM_QUANTUM_TOKEN")
        if not token:
            raise RuntimeError(
                "No hay cuenta IBM guardada ni IBM_QUANTUM_TOKEN en .env. Ver README §IBM Quantum."
            ) from None
        instance = os.getenv("IBM_QUANTUM_INSTANCE") or None
        return QiskitRuntimeService(channel="ibm_quantum_platform", token=token, instance=instance)


def fake_backend():
    """Copia local del ruido de un procesador IBM Heron. No necesita cuenta."""
    return FakeFez()


def _parameter_matrix(circuit: QuantumCircuit, X: np.ndarray, theta: np.ndarray) -> np.ndarray:
    """Valores de parámetros en el orden de ``circuit.parameters``, uno por fila de X."""
    flat_theta = np.asarray(theta, dtype=float).ravel()
    rows = []
    for x in np.atleast_2d(X):
        rows.append(
            [float(x[p.index]) if p.vector.name == "x" else flat_theta[p.index] for p in circuit.parameters]
        )
    return np.array(rows)


def run_expectations(
    X: np.ndarray, theta: np.ndarray, backend, shots: int = 1024
) -> tuple[np.ndarray, object]:
    """Evalúa ⟨Z⟩ del VQC congelado en ``backend`` (fake o real) para cada fila de X.

    Devuelve (expectativas, job). Con un backend real esto **consume minutos de QPU**.
    """
    theta = np.asarray(theta, dtype=float).reshape(-1, 3)
    qc = reuploading_circuit(n_layers=theta.shape[0] - 1)
    qc.measure_all()

    pm = generate_preset_pass_manager(backend=backend, optimization_level=3)
    isa = pm.run(qc)
    values = _parameter_matrix(isa, X, theta)

    sampler = SamplerV2(mode=backend)
    job = sampler.run([(isa, values)], shots=shots)
    bitarray = job.result()[0].data.meas
    # Para cada combinación de parámetros: P(0) − P(1)
    p1 = bitarray.bitcount()  # número de unos por shot (1 qubit ⇒ 0 o 1)
    expz = 1 - 2 * p1.mean(axis=-1)
    return np.asarray(expz).reshape(-1), job


def save_job(name: str, X, expz, theta, backend, job=None, extra: dict | None = None) -> Path:
    """Guarda el resultado en results/qpu_jobs/<name>.json (respaldo para la demo en vivo)."""
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    payload = {
        "name": name,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "backend": getattr(backend, "name", str(backend)),
        "job_id": job.job_id() if job is not None and hasattr(job, "job_id") else None,
        "theta": np.asarray(theta).tolist(),
        "X": np.asarray(X).tolist(),
        "expectation_z": np.asarray(expz).tolist(),
        **(extra or {}),
    }
    path = RESULTS_DIR / f"{name}.json"
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return path


def _check() -> None:
    service = get_service()
    backends = service.backends(simulator=False, operational=True)
    print("Backends disponibles:", [b.name for b in backends])
    best = service.least_busy(simulator=False, operational=True)
    print(f"Menos ocupado: {best.name} ({best.num_qubits} qubits), cola = {best.status().pending_jobs}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Utilidades IBM Quantum del proyecto")
    parser.add_argument("--check", action="store_true", help="probar credenciales y listar backends")
    args = parser.parse_args()
    if args.check:
        _check()
    else:
        parser.print_help()
