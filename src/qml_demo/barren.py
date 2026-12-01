"""Barren plateaus: cómo se aplana el paisaje de costo al crecer el circuito.

Experimento (McClean et al., 2018; Cerezo et al., 2021):

* Ansatz "hardware-efficient" de n qubits: por capa, Ry y Rz en cada qubit + anillo de CZ.
* Se toman muchos θ al azar y se calcula ∂C/∂θ_0 con la regla parameter-shift.
* Se mide Var[∂C/∂θ_0] en función de n.

Dos costos:
* **Global**: C = 1 − P(|0…0⟩)          → mira los n qubits a la vez.
* **Local** : C = 1 − (1/n) Σ_j P(q_j = 0) → promedio de mediciones de 1 qubit.

Predicción: con costo global la varianza cae ~exponencialmente con n (paisaje plano);
con costo local y poca profundidad cae mucho más lento.
"""

from __future__ import annotations

import numpy as np
from qiskit import QuantumCircuit
from qiskit.circuit import ParameterVector
from qiskit.quantum_info import Statevector


def hardware_efficient_ansatz(n_qubits: int, n_layers: int) -> QuantumCircuit:
    theta = ParameterVector("θ", 2 * n_qubits * n_layers)
    qc = QuantumCircuit(n_qubits)
    k = 0
    for _ in range(n_layers):
        for q in range(n_qubits):
            qc.ry(theta[k], q)
            qc.rz(theta[k + 1], q)
            k += 2
        if n_qubits > 1:
            for q in range(n_qubits):
                qc.cz(q, (q + 1) % n_qubits)
    return qc


def _cost(qc: QuantumCircuit, values: np.ndarray, kind: str) -> float:
    probs = Statevector.from_instruction(qc.assign_parameters(values)).probabilities()
    n = qc.num_qubits
    if kind == "global":
        return 1.0 - probs[0]
    # local: P(q_j = 0) para cada qubit j (bit j del índice de la base)
    idx = np.arange(probs.size)
    p0 = [probs[((idx >> j) & 1) == 0].sum() for j in range(n)]
    return 1.0 - float(np.mean(p0))


def gradient_variance(
    n_qubits: int, n_layers: int, kind: str = "global", n_samples: int = 200, seed: int = 0
) -> float:
    """Var[∂C/∂θ_0] sobre θ uniformes en [0, 2π)."""
    qc = hardware_efficient_ansatz(n_qubits, n_layers)
    rng = np.random.default_rng(seed)
    grads = []
    for _ in range(n_samples):
        th = rng.uniform(0, 2 * np.pi, qc.num_parameters)
        plus, minus = th.copy(), th.copy()
        plus[0] += np.pi / 2
        minus[0] -= np.pi / 2
        grads.append(0.5 * (_cost(qc, plus, kind) - _cost(qc, minus, kind)))
    return float(np.var(grads))


def scan(
    qubits=range(2, 9), configs=(("global", "deep"), ("local", "shallow")), n_samples: int = 200
) -> dict:
    """Barre n y devuelve {etiqueta: [Var por cada n]}. deep: L = 5n; shallow: L = 2."""
    out = {}
    for kind, depth in configs:
        label = f"costo {kind}, {'profundo (L=5n)' if depth == 'deep' else 'poco profundo (L=2)'}"
        out[label] = [
            gradient_variance(n, 5 * n if depth == "deep" else 2, kind, n_samples) for n in qubits
        ]
    return {"n": list(qubits), "variances": out}
